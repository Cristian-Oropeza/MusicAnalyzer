# MusicAnalyzer

Aplicación web para analizar artistas musicales combinando las APIs de YouTube, Spotify y Google Gemini. Hecha en Python con Flask.

## Qué hace

Dada una consulta de artista, consume las APIs externas, agrega la información y la presenta en una vista web unificada.

## Stack

- **Backend:** Python · Flask
- **Integraciones:** YouTube Data API · Spotify Web API · Google Gemini
- **Frontend:** HTML · Jinja templates

## Estructura

```
app.py          Entrada de la aplicación Flask
services/       Clientes de APIs externas
templates/      Vistas HTML
test.py         Pruebas
```

## Cómo correrlo

```bash
pip install flask requests google-generativeai spotipy
python app.py
```

Requiere llaves de API para YouTube, Spotify y Gemini en variables de entorno.

## Autor

Cristian Oropeza Yepiz · [LinkedIn](https://linkedin.com/in/cristian-oropeza-yepiz) · [Perfil GitHub](https://github.com/Cristian-Oropeza)
