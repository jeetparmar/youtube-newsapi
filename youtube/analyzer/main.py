from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import os
import uuid
import traceback

from downloader.yt_downloader import download_audio
from transcriber.whisper_transcriber import transcribe_audio
from agents.summarizer_agent import summarize_text

app = FastAPI()

class VideoRequest(BaseModel):
    url: str

@app.post("/summarize")
def summarize_video(request: VideoRequest):
    try:
        uid = str(uuid.uuid4())
        audio_path_lbl = f"temp_{uid}"
        
        audio_path = download_audio(request.url, output_path=audio_path_lbl)
        print(f'audio_path: {audio_path}')
        transcription = transcribe_audio(audio_path)
        summary = summarize_text(transcription)
        
        os.remove(audio_path)

        # Save the summary to a file
        summary_path = f"summary_{uid}.txt"
    
        with open(summary_path, 'w', encoding='utf-8') as f:
            f.write(summary)

        return {
            "summary": summary
        }

    
    except Exception as e:
        traceback.print_exc()  # 👈 prints error to terminal
        raise HTTPException(status_code=500, detail=str(e))


# ---------------------------------------------------------------------------------

# uvicorn analyzer.main:app --reload
# curl -X POST http://localhost:8000/summarize -H "Content-Type: application/json" -d '{"url": "https://www.youtube.com/watch?v=Xdadlmdk8m0"}'

# ---------------------------------------------------------------------------------



