# RAG PDF Agent

Sistema inteligente basado en Retrieval-Augmented Generation (RAG) capaz de analizar documentos PDF y responder preguntas utilizando inteligencia artificial.

---

# Descripción

Este proyecto permite:

- Subir documentos PDF
- Procesar y dividir el contenido en fragmentos
- Generar embeddings semánticos
- Realizar búsqueda contextual usando FAISS
- Consultar un modelo LLM (Gemini)
- Mantener memoria conversacional
- Gestionar usuarios y roles
- Visualizar consultas mediante un panel supervisor

El sistema utiliza una arquitectura moderna basada en FastAPI, MongoDB, Astro y TailwindCSS.

---

# Tecnologías Utilizadas

## Backend
- FastAPI
- Python
- FAISS
- Sentence Transformers
- Gemini API
- MongoDB
- JWT Authentication

## Frontend
- Astro
- TailwindCSS

## Base de Datos
- MongoDB Atlas

## Deploy
- Render
- Netlify / Vercel

---

# Arquitectura del Sistema

```txt
Usuario
   ↓
Frontend Astro
   ↓
API FastAPI
   ↓
RAG Pipeline
   ↓
FAISS + Embeddings
   ↓
Gemini API
   ↓
MongoDB Atlas