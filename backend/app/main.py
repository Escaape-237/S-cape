

from fastapi import FastAPI

app = FastAPI(title="Scape API")

@app.get("/health")
def health():
    return {"status": "ok"}