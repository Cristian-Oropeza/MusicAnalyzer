import os
import requests
from dotenv import load_dotenv

load_dotenv()

SPOTIFY_CLIENT_ID = os.getenv("SPOTIFY_CLIENT_ID")
SPOTIFY_CLIENT_SECRET = os.getenv("SPOTIFY_CLIENT_SECRET")

def get_token():
    url = "https://accounts.spotify.com/api/token"
    response = requests.post(url, data={
        "grant_type": "client_credentials",
        "client_id": SPOTIFY_CLIENT_ID,
        "client_secret": SPOTIFY_CLIENT_SECRET,
    })
    return response.json().get("access_token")


def search_artist(name):
    token = get_token()
    url = "https://api.spotify.com/v1/search"
    headers = {"Authorization": f"Bearer {token}"}
    params = {"q": name, "type": "artist", "limit": 1}
    response = requests.get(url, headers=headers, params=params)
    data = response.json()

    artists = data.get("artists", {}).get("items", [])
    if not artists:
        return None

    artist = artists[0]
    return {
        "id": artist["id"],
        "name": artist["name"],
        "image": artist["images"][0]["url"] if artist["images"] else None,
        "followers": artist["followers"]["total"],
        "popularity": artist["popularity"],
        "genres": artist["genres"],
        "spotify_url": artist["external_urls"].get("spotify"),
    }


def get_top_tracks(artist_id):
    token = get_token()
    url = f"https://api.spotify.com/v1/artists/{artist_id}/top-tracks"
    headers = {"Authorization": f"Bearer {token}"}
    params = {"market": "MX"}
    response = requests.get(url, headers=headers, params=params)
    data = response.json()

    tracks = []
    for track in data.get("tracks", [])[:10]:
        tracks.append({
            "name": track["name"],
            "album": track["album"]["name"],
            "popularity": track["popularity"],
            "preview_url": track.get("preview_url"),
            "image": track["album"]["images"][0]["url"] if track["album"]["images"] else None,
            "spotify_url": track["external_urls"].get("spotify"),
            "duration_ms": track.get("duration_ms", 0),
        })
    return tracks


def get_popular_artists_mexico():
    token = get_token()
    headers = {"Authorization": f"Bearer {token}"}

    url = "https://api.spotify.com/v1/search"
    params = {
        "q": "genre:latin",
        "type": "artist",
        "market": "MX",
        "limit": 10,
    }
    response = requests.get(url, headers=headers, params=params)
    data = response.json()

    artists = []
    for artist in data.get("artists", {}).get("items", []):
        artists.append({
            "name": artist.get("name"),
            "image": artist["images"][0]["url"] if artist.get("images") else None,
            "popularity": artist.get("popularity", 0),
        })

    return artists