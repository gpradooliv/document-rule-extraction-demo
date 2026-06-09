from fastapi import FastAPI
app = FastAPI(title="document-rule-extraction-demo", version="0.1.0")
@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok", "service": "document-rule-extraction-demo"}
