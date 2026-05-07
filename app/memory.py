conversation_history = []
document_summary = ""


def save_conversation(question, answer):
    global conversation_history

    conversation_history.append({
        "question": question,
        "answer": answer
    })

    if len(conversation_history) > 5:
        conversation_history.pop(0)


def get_conversation_context():
    global conversation_history

    text = ""
    for item in conversation_history:
        text += f"Usuario: {item['question']}\nAgente: {item['answer']}\n"

    return text


def save_document_summary(summary):
    global document_summary
    document_summary = summary


def get_document_summary():
    return document_summary