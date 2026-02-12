from fastapi import FastAPI
from pydantic import BaseModel

from main import generate_video

app=FastAPI()

class VideoRequest(BaseModel):
  title:str
  scene_count:int
  job_id:str

@app.post("/generate")
def generate(req:VideoRequest):
  output_path=generate_video(req.title,req.scene_count,req.job_id)
  return {"video_path":output_path}
