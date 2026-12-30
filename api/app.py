
from flask import Flask, request, redirect, jsonify
import os
import jiosaavn
from traceback import print_exc
from flask_cors import CORS

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET", "jiosaavn-secret")
CORS(app)

@app.route("/")
def home():
    return jsonify({"status": "running", "message": "JioSaavn API is live"})

@app.route("/result/")
def result():
    query = request.args.get("query")
    lyrics = request.args.get("lyrics", "false").lower() != "false"

    if not query:
        return jsonify({"status": False, "error": "Query is required"}), 400

    try:
        if "saavn" not in query:
            return jsonify(jiosaavn.search_for_song(query, lyrics, True))

        if "/song/" in query:
            song_id = jiosaavn.get_song_id(query)
            return jsonify(jiosaavn.get_song(song_id, lyrics))

        if "/album/" in query:
            album_id = jiosaavn.get_album_id(query)
            return jsonify(jiosaavn.get_album(album_id, lyrics))

        if "/playlist/" in query or "/featured/" in query:
            playlist_id = jiosaavn.get_playlist_id(query)
            return jsonify(jiosaavn.get_playlist(playlist_id, lyrics))

        return jsonify({"status": False, "error": "Unsupported URL"}), 400

    except Exception as error:
        print_exc()
        return jsonify({"status": False, "error": str(error)}), 500

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5100)))
  
