from fastapi import FastAPI, UploadFile, File
from fastapi.responses import JSONResponse
import shutil
import os
from audio_analyzer import analyze_audio
from stem_separator import separate_stems

app = FastAPI(title="Street Dance DJ - Core API")
UPLOAD_DIR = "uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)

@app.post("/api/upload_and_analyze")
async def upload_and_analyze(file: UploadFile = File(...)):
    """P0: 导入音乐后自动计算BPM、Key并打标签"""
    file_path = os.path.join(UPLOAD_DIR, file.filename)
    
    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)
        
    analysis_result = analyze_audio(file_path)
    
    return {
        "message": "P0 分析完成",
        "file_path": file_path, 
        "analysis": analysis_result
    }

@app.post("/api/separate_stems")
async def separate_stems_api(file_path: str):
    """P1: 将音乐拆分为独立音轨"""
    if not os.path.exists(file_path):
        return JSONResponse(status_code=404, content={"message": "找不到音频文件"})
        
    result = separate_stems(file_path)
    return result