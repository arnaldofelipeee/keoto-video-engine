from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import subprocess
import uuid
import os

app = FastAPI()

class VideoRequest(BaseModel):
    url: str

@app.get("/")
def read_root():
    return {"status": "KEOTO video engine online"}

@app.post("/generate-cuts")
def generate_cuts(req: VideoRequest):
    video_id = str(uuid.uuid4())
    os.makedirs("videos", exist_ok=True)

    input_path = f"videos/{video_id}.mp4"

    try:
        subprocess.run(
            ["yt-dlp", "-f", "mp4", "-o", input_path, req.url],
            check=True
        )
    except Exception:
        raise HTTPException(status_code=400, detail="Erro ao baixar o vídeo")

    return {
        "message": "Vídeo recebido com sucesso",
        "video_id": video_id
    }
