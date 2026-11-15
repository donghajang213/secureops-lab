from fastapi import FastAPI

app = FastAPI(title="SecureOps Lab")


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "broken"}
