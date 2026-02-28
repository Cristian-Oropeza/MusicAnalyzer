from flask import Flask, render_template, request, redirect, url_for
from services.spotify_service import search_artist, get_top_tracks, get_popular_artists_mexico
from services.youtube_service import search_videos
from services.ai_service import generate_analysis

print("Iniciando app...")

app = Flask(__name__)
print("Flask creado")

@app.route("/", methods=["GET"])
def index():
    popular_artists = get_popular_artists_mexico()
    return render_template("index.html", popular_artists=popular_artists)


@app.route("/search", methods=["POST"])
def search():
    artist_name = request.form.get("artist_name", "").strip()
    if not artist_name:
        return redirect(url_for("index"))

    # Spotify
    artist = search_artist(artist_name)
    if not artist:
        return render_template("index.html", error=f'No se encontró el artista "{artist_name}"', popular_artists=get_popular_artists_mexico())

    tracks = get_top_tracks(artist["id"])

    # Métricas Spotify
    avg_track_popularity = (
        sum(t["popularity"] for t in tracks) // len(tracks) if tracks else 0
    )

    # YouTube
    videos, avg_views, top_video = search_videos(artist["name"])

    # Análisis IA
    ai_analysis = generate_analysis(
        artist_name=artist["name"],
        popularity=artist["popularity"],
        followers=artist["followers"],
        genres=artist["genres"],
        avg_track_pop=avg_track_popularity,
        avg_views=avg_views,
    )

    return render_template(
        "results.html",
        artist=artist,
        tracks=tracks,
        avg_track_popularity=avg_track_popularity,
        videos=videos,
        avg_views=avg_views,
        avg_views_formatted=f"{avg_views:,}",
        top_video=top_video,
        ai_analysis=ai_analysis,
    )


if __name__ == "__main__":
    print("Antes de correr servidor")
    app.run(debug=True)