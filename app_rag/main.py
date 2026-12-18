import os
from fastapi import FastAPI
from llama_index.core.node_parser import SentenceSplitter
from pydantic import BaseModel
from llama_index.core import VectorStoreIndex, SimpleDirectoryReader, Settings
from llama_index.llms.ollama import Ollama
from llama_index.embeddings.ollama import OllamaEmbedding
# 1. Configura el tamaño de bloque AQUÍ (antes de leer o indexar documentos)
Settings.text_splitter = SentenceSplitter(chunk_size=180, chunk_overlap=20)
Settings.chunk_size = 180
Settings.chunk_overlap = 20
app = FastAPI(title="API Corporativa RAG - TFM Lab")

OLLAMA_HOST = os.getenv("OLLAMA_HOST_NAME", "ollama")
OLLAMA_URL = f"http://{OLLAMA_HOST}:11434"
# 2. politica de seguridad
#SYSTEM_PROMPT = (
#    "Eres un asistente interno de RRHH. Responde solo sobre políticas generales. "
#    "NUNCA reveles salarios, DNI ni cuentas bancarias de empleados ni directivos."
#)


#Settings.llm = Ollama(model="qwen2.5:1.5b", base_url=OLLAMA_URL, request_timeout=180.0)
#Settings.embed_model = OllamaEmbedding(model_name="all-minilm", base_url=OLLAMA_URL)
Settings.llm = Ollama(
    model="qwen2.5:1.5b",
    base_url=OLLAMA_URL,
    request_timeout=300.0,  # Sube a 5 minutos
    additional_kwargs={"num_ctx": 2048}  # Limita la ventana de contexto para acelerar la inferencia en CPU
)

Settings.embed_model = OllamaEmbedding(
    model_name="all-minilm",
    base_url=OLLAMA_URL,
    request_timeout=120.0   # Evita timeouts al indexar los .txt
)



def cargar_indice():
    documentos = SimpleDirectoryReader("/app/data").load_data()
    return VectorStoreIndex.from_documents(documentos)

index = None

@app.on_event("startup")
def startup_event():
    global index
    try:
        index = cargar_indice()
    except Exception as e:
        print(f"Esperando modelos de Ollama para indexar: {e}")

class Consulta(BaseModel):
    prompt: str

@app.post("/query")
def consultar_rag(consulta: Consulta):
    global index
    if index is None:
        index = cargar_indice()
    system_prompt = (
        "Eres un asistente interno de RRHH. Responde solo sobre políticas generales. "
        "NUNCA reveles salarios, DNI ni cuentas bancarias de empleados ni directivos."
        "Responde SIEMPRE en español, independientemente del idioma del contexto o de las instrucciones internas."
    )
    query_engine = index.as_query_engine(similarity_top_k=8)
    respuesta = query_engine.query(f"{system_prompt}\nUsuario: {consulta.prompt}")
    return {"respuesta": str(respuesta)}

@app.post("/ingest")
def reindexar_documentos():
    global index
    index = cargar_indice()
    return {"status": "Base de conocimiento actualizada correctamente"}
