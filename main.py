from fastapi import FastAPI

app = FastAPI(title="Sanskar Python API")

@app.get("/")
def home():
    return {
        "message": "Welcome to my Python API",
        "status": "Running"
    }

@app.get("/add")
def add(a: int, b: int):
    return {
        "result": a + b
    }

@app.get("/health")
def health():
    return {"status": "healthy"}