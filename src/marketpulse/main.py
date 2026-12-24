from fastapi import FastAPI

app = FastAPI(
    title="Marketpulse API",
    description="Marketpulse intelligence and inventory forecasting platform",
    version="0.1.0",
)

@app.get("/health", tags=["Health"])
def health_check() -> dict[str, str]:
    return {"status": "healthy",
            "application": "Marketpulse",
            }