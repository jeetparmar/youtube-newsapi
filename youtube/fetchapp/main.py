from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from .models import SearchQuery
from .youtube_service import search_youtube_videos
import os

app = FastAPI(title="YouTube Video Search API")

@app.post("/search")
def search_videos(query: SearchQuery):
    results = search_youtube_videos(query.query, query.max_results)
    return {"query": query.query, "results": results}

# Serve static HTML
app.mount("/static", StaticFiles(directory="static"), name="static")

@app.get("/")
def serve_index():
    return FileResponse(os.path.join("static", "index.html"))


#--------------------------------------------------------------------------------------

# uvicorn fetchapp.main:app --reload
# http://127.0.0.1:8000/docs -> swagger
# http://127.0.0.1:8000

#--------------------------------------------------------------------------------------

# from fastapi import FastAPI, HTTPException
# from .models import SearchQuery
# from .youtube_service import search_youtube_videos

# app = FastAPI(title="YouTube Video Search API")

# @app.post("/search")
# def search_videos(query: SearchQuery):
#     try:
#         results = search_youtube_videos(query.query, query.max_results)
#         return {"query": query.query, "results": results}
#     except Exception as e:
#         raise HTTPException(status_code=500, detail=str(e))
