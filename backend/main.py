from fastapi import FastAPI

from backend.api.chat import router

app = FastAPI(
    title="Executive AI",
    version="0.1.0",
    description="Local AI Executive Assistant powered by Ollama",
)

app.include_router(router)


@app.get("/")
def root():
    return {
        "status": "running",
        "assistant": "Executive AI"
    }