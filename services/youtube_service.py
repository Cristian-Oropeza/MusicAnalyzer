import os
import requests
from dotenv import load_dotenv

load_dotenv()

YOUTUBE_API_KEY = os.getenv("YOUTUBE_API_KEY")

def search_videos(artist_name):
    # Paso 1: buscar videos
    search_url = "https://www.googleapis.com/youtube/v3/search"
    params = {
        "part": "snippet",
        "q": f"{artist_name} official music video",
        "type": "video",
        "videoEmbeddable": "true",
        "maxResults": 6,
        "key": YOUTUBE_API_KEY,
    }
    response = requests.get(search_url, params=params)
    data = response.json()

    video_ids = []
    videos_basic = []

    for item in data.get("items", []):
        video_id = item["id"]["videoId"]
        video_ids.append(video_id)
        videos_basic.append({
            "id": video_id,
            "title": item["snippet"]["title"],
        })

    if not video_ids:
        return [], 0, None

    # Paso 2: obtener estadísticas (vistas)
    stats_url = "https://www.googleapis.com/youtube/v3/videos"
    stats_params = {
        "part": "statistics",
        "id": ",".join(video_ids),
        "key": YOUTUBE_API_KEY,
    }
    stats_response = requests.get(stats_url, params=stats_params)
    stats_data = stats_response.json()

    stats_map = {}
    for item in stats_data.get("items", []):
        vid_id = item["id"]
        views = int(item["statistics"].get("viewCount", 0))
        stats_map[vid_id] = views

    # Paso 3: combinar
    videos = []
    for v in videos_basic:
        views = stats_map.get(v["id"], 0)
        videos.append({
            "id": v["id"],
            "title": v["title"],
            "views": views,
            "views_formatted": f"{views:,}",
        })

    # Métricas
    total_views = sum(v["views"] for v in videos)
    avg_views = total_views // len(videos) if videos else 0
    top_video = max(videos, key=lambda x: x["views"]) if videos else None

    return videos, avg_views, top_video