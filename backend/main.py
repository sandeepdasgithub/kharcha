from fastapi import FastAPI

app = FastAPI(title="Khrcha API")

@app.get("/")
def home():
    return {"message": "Khrcha Backend Running Successfully"}

@app.get("/api/health")
def health():
    return {"status": "success"}
