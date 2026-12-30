
import requests
import endpoints
import helper
import json
import re

def search_for_song(query, lyrics=False, songdata=True):
    response = requests.get(
        endpoints.search_base_url + requests.utils.quote(query),
        timeout=25
    )
    response.raise_for_status()
    data = response.json()
    songs = data.get("songs", {}).get("data", [])

    if not songdata:
        return songs

    results = []
    for song in songs:
        details = get_song(song["id"], lyrics)
        if details:
            results.append(details)
    return results

def get_song(song_id, lyrics=False):
    try:
        url = endpoints.song_details_base_url + str(song_id)
        response = requests.get(url, timeout=25)
        response.raise_for_status()
        data = response.json()
        return helper.format_song(data[str(song_id)], lyrics)
    except Exception:
        return None

def get_song_id(url):
    response = requests.get(url, timeout=25)
    response.raise_for_status()
    match = re.search(r'"pid":"([^"]+)"', response.text)
    if not match:
        raise ValueError("Song ID not found")
    return match.group(1)

def get_album_id(url):
    response = requests.get(url, timeout=25)
    response.raise_for_status()
    match = re.search(r'"album_id":"([^"]+)"', response.text)
    if not match:
        raise ValueError("Album ID not found")
    return match.group(1)

def get_playlist_id(url):
    response = requests.get(url, timeout=25)
    response.raise_for_status()
    match = re.search(r'"type":"playlist","id":"([^"]+)"', response.text)
    if not match:
        raise ValueError("Playlist ID not found")
    return match.group(1)

def get_album(album_id, lyrics=False):
    try:
        url = endpoints.album_details_base_url + str(album_id)
        response = requests.get(url, timeout=25)
        response.raise_for_status()
        return helper.format_album(response.json(), lyrics)
    except Exception:
        return None

def get_playlist(list_id, lyrics=False):
    try:
        url = endpoints.playlist_details_base_url + str(list_id)
        response = requests.get(url, timeout=25)
        response.raise_for_status()
        return helper.format_playlist(response.json(), lyrics)
    except Exception:
        return None

def get_lyrics(song_id):
    response = requests.get(endpoints.lyrics_base_url + str(song_id), timeout=25)
    response.raise_for_status()
    return response.json().get("lyrics")
  
