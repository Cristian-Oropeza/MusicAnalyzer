import os
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()

genai.configure(api_key=os.getenv("GEMINI_API_KEY"))
model = genai.GenerativeModel("gemini-3-flash-preview")

def generate_analysis(artist_name, popularity, followers, genres, avg_track_pop, avg_views):
    genres_str = ", ".join(genres) if genres else "No especificados"
    followers_fmt = f"{followers:,}"
    avg_views_fmt = f"{avg_views:,}"

    prompt = f"""Analiza brevemente la presencia digital del siguiente artista musical.

Datos:
Nombre: {artist_name}
Popularidad Spotify: {popularity}/100
Seguidores: {followers_fmt}
Géneros: {genres_str}
Promedio popularidad canciones: {avg_track_pop}/100
Promedio vistas en YouTube: {avg_views_fmt}

Genera un análisis profesional corto (máximo 150 palabras) sobre su impacto digital, posicionamiento y alcance multiplataforma."""

    try:
        response = model.generate_content(prompt)
        return response.text

    except Exception as e:
        return f"⚠️ No se pudo generar el análisis: {str(e)}"