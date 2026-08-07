from fastapi import FastAPI

app = FastAPI(title="Smart Route Optimizer API")

@app.get("/health")
def health_check():
    return {"status": "ok"}