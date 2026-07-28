from dotenv import load_dotenv
import os

load_dotenv()

MODEL = os.getenv("MODEL", "llama3.2:latest")
HOST = os.getenv("HOST", "127.0.0.1")
PORT = int(os.getenv("PORT", "8000"))
OLLAMA_URL = os.getenv("OLLAMA_URL", "http://localhost:11434")