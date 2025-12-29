import requests
from .config import YOUTUBE_API_KEY, YOUTUBE_API_BASE_URL

def search_youtube_videos(query: str, max_results: int = 5):
    url = f"{YOUTUBE_API_BASE_URL}/search"
    params = {
        "part": "snippet",
        "q": query,
        "type": "video",
        "maxResults": max_results,
        "videoDuration": "short",
        "videoDefinition": "high",
        "videoEmbeddable": "true",
        "order": "viewCount",
        "key": YOUTUBE_API_KEY
    }
    
    response = requests.get(url, params=params)
    response.raise_for_status()
    items = response.json().get("items", [])

    videos = []
    for item in items:
        video_id = item["id"]["videoId"]
        title = item["snippet"]["title"]
        description = item["snippet"]["description"]
        thumbnail = item["snippet"]["thumbnails"]["high"]["url"]
        video_url = f"https://www.youtube.com/watch?v={video_id}"
        
        videos.append({
            "video_id": video_id,
            "title": title,
            "description": description,
            "thumbnail": thumbnail,
            "url": video_url
        })
    
    return videos
