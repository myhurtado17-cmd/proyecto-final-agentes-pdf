import faiss
import numpy as np
import os
from dotenv import load_dotenv
from sentence_transformers import SentenceTransformer
from google import genai

from app.memory import (
    save_conversation,
    get_conversation_context,
    save_document_summary,
    get_document_summary
)

load_dotenv()

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))
embedding_model = SentenceTransformer("all-MiniLM-L6-v2")

index = None
chunks_store = []


# CREAR EMBEDDINGS

def create_embeddings(chunks):
    global index, chunks_store

    embeddings = embedding_model.encode(chunks)
    embeddings = np.array(embeddings).astype("float32")

    dimension = embeddings.shape[1]
    index = faiss.IndexFlatL2(dimension)
    index.add(embeddings)

    chunks_store = chunks

    generate_global_summary()


# RESUMEN MAESTRO DEL DOCUMENTO
def generate_global_summary():
    global chunks_store

    first_part = "\n\n".join(chunks_store[:10])

    prompt = f"""
Eres un experto en análisis documental. Analiza este documento y genera:

1. tema principal
2. objetivo del documento
3. contexto general
4. posibles conclusiones

Haz un resumen inteligente de máximo 2 párrafos.

si la pregunta no tiene que ver con el documento, di "No encontré una referencia clara sobre eso dentro del documento."

Documento:
{first_part}
"""

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt
    )

    save_document_summary(response.text)


# DETECTOR DE INTENCIÓN
def detect_intent(question: str):
    q = question.lower()

    if any(x in q for x in [
        "de qué trata", "de que trata", "tema principal",
        "resumen del documento", "qué habla", "que habla", "resumelo"
    ]):
        return "summary"

    elif any(x in q for x in [
        "dame contexto", "contexto del documento", "explica el documento",
        "de qué va", "de que va"
    ]):
        return "context"

    elif any(x in q for x in [
        "conclusión", "conclusion", "resultado final"
    ]):
        return "conclusion"

    elif any(x in q for x in [
        "explícame", "explicame", "más sencillo", "mas sencillo"
    ]):
        return "friendly"

    else:
        return "specific"


# BÚSQUEDA SEMÁNTICA
def search(query, intent="specific", k=4):
    global index

    if index is None:
        raise ValueError("Primero debes subir un PDF")

    if intent in ["summary", "context", "conclusion"]:
        return chunks_store[:8]

    emb = embedding_model.encode([query])
    emb = np.array(emb).astype("float32")

    distances, indices = index.search(emb, k)

    return [chunks_store[i] for i in indices[0]]


# CONSULTA AL LLM

def ask_llm(query, context_chunks, intent="specific"):
    context = "\n\n".join(context_chunks)
    memory_context = get_conversation_context()
    global_summary = get_document_summary()

    prompt = f"""
Eres un agente conversacional experto en análisis documental.

Debes hablar como un asistente humano, amigable e inteligente.
NO copies literal el texto del PDF.
Debes interpretar la información y responder de forma natural.

Tu personalidad:
- conversacional
- explicativa
- contextual
- amigable
- clara

Si el usuario pide:
- resumen -> explica de qué trata
- contexto -> dale panorama general
- conclusión -> explica hallazgos
- pregunta específica -> responde con claridad

Si no existe suficiente información di:
"No encontré una referencia clara sobre eso dentro del documento."

Resumen global del documento:
{global_summary}

Conversación previa:
{memory_context}

Fragmentos relevantes:
{context}

Pregunta:
{query}
"""

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt
    )

    answer = response.text

    save_conversation(query, answer)

    return answer