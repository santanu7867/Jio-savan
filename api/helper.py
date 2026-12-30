import base64
import jiosaavn
from pyDes import *

def format_song(data, lyrics=False):
    try:
        data["media_url"] = decrypt_url(data["encrypted_media_url"])
        if data.get("320kbps") != "true":
            data["media_url"] = data["media_url"].replace("_320.mp4", "_160.mp4")
        data["media_preview_url"] = data["media_url"].replace("_320.mp4", "_96_p.mp4").replace("_160.mp4", "_96_p.mp4").replace("//aac.", "//preview.")
    except (KeyError, TypeError):
        pass

    for key in ["song", "music", "singers", "starring", "album", "primary_artists"]:
        if isinstance(data.get(key), str):
            data[key] = format_text(data[key])

    if data.get("image"):
        data["image"] = data["image"].replace("150x150", "500x500")

    if lyrics:
        data["lyrics"] = jiosaavn.get_lyrics(data["id"]) if data.get("has_lyrics") == "true" else None

    if "copyright_text" in data:
        data["copyright_text"] = data["copyright_text"].replace("&copy;", "©")

    return data

def format_album(data, lyrics=False):
    if data.get("image"):
        data["image"] = data["image"].replace("150x150", "500x500")
    for key in ["name", "primary_artists", "title"]:
        if isinstance(data.get(key), str):
            data[key] = format_text(data[key])
    for song in data.get("songs", []):
        format_song(song, lyrics)
    return data

def format_playlist(data, lyrics=False):
    for key in ["firstname", "listname"]:
        if isinstance(data.get(key), str):
            data[key] = format_text(data[key])
    for song in data.get("songs", []):
        format_song(song, lyrics)
    return data

def format_text(value):
    return value.replace("&quot;", "'").replace("&amp;", "&").replace("&#039;", "'")

def decrypt_url(url):
    cipher = des(b"38346591", ECB, b"\0\0\0\0\0\0\0\0", pad=None, padmode=PAD_PKCS5)
    decoded = base64.b64decode(url.strip())
    return cipher.decrypt(decoded, padmode=PAD_PKCS5).decode("utf-8").replace("_96.mp4", "_320.mp4")
  
