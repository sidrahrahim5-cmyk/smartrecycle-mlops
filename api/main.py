from fastapi import FastAPI, UploadFile, File
from PIL import Image
import io
from pydantic import BaseModel

# FastAPI application instance
app = FastAPI(title="SmartRecycle API", version="1.0.0")

class PredictionRequest(BaseModel):
    filename:str

@app.get("/health", tags=["Health Check"])
def health_check():
    """
    Health check endpoint to verify that the API is running.
    """
    return {"status": "ok", "message": "SmartRecycle API is running!"}

@app.post("/predict")
async def predict(file: UploadFile = File(...)):
    # 1) Read bytes
    content = await file.read()

    # 2) Convert bytes -> PIL image (RGB)
    img = Image.open(io.BytesIO(content)).convert("RGB")

    # NOTE: Abhi model connect nahi; bas confirm karein image read ho rahi hai
    width, height = img.size

    return {
        "filename": file.filename,
        "image_size": [width, height],
        "predicted_class": "plastic",
        "confidence": 0.87,
        "disposal_tip": "Rinse it, then put it in plastic recycling bin (if available).",
    }