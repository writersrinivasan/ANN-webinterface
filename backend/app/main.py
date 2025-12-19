from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from pydantic import BaseModel
from typing import List
import torch
import os
from .model import SimpleANN

app = FastAPI(title="ANN Inference API")

# Allow CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], # Relaxed for static file serving
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize model
model = SimpleANN()
model.eval()

# Serve Static Files
current_dir = os.path.dirname(os.path.abspath(__file__))
# app/main.py -> backend/app -> backend -> root -> root/frontend
frontend_path = os.path.join(current_dir, "../../frontend")
app.mount("/static", StaticFiles(directory=frontend_path), name="static")

@app.get("/")
async def read_index():
    return FileResponse(os.path.join(frontend_path, "index.html"))




class InferenceRequest(BaseModel):
    features: List[float]

class InferenceResponse(BaseModel):
    prediction: float
    confidence: float

@app.post("/predict", response_model=InferenceResponse)
async def predict(request: InferenceRequest):
    if len(request.features) != 10:
        raise HTTPException(status_code=400, detail="Input must have exactly 10 features")
    
    try:
        input_tensor = torch.tensor([request.features], dtype=torch.float32)
        with torch.no_grad():
            output = model(input_tensor)
            score = output.item()
            
        return InferenceResponse(
            prediction=score,
            confidence=score # In binary class, score is confidence of class 1
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/health")
def health_check():
    return {"status": "ok", "model_loaded": True}

# Ensure style.css and app.js are served at root level if referenced relatively
@app.get("/{filename}")
async def serve_file(filename: str):
    file_path = os.path.join(frontend_path, filename)
    if os.path.exists(file_path):
        return FileResponse(file_path)
    raise HTTPException(status_code=404, detail="File not found")
