import os
from fastapi import FastAPI
import uvicorn

app = FastAPI(title="Render FastAPI Single File")

@app.get("/")
def root():
    return {"msg": "Hello from Render"}

@app.get("/health")
def health():
    return {"status": "ok"}

@app.get("/add")
def add(a: int = 0, b: int = 0):
    return {"result": a + b}

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 10000))
    uvicorn.run(
        "main:app",
        host="0.0.0.0",   # ✅ Render 必须
        port=port,
        reload=False,
    )