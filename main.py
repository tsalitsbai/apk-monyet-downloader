from flask import Flask, request, send_file
import yt_dlp
import os
import uuid

app = Flask(__name__)

os.makedirs("downloads", exist_ok=True)

@app.route("/", methods=["GET", "POST"])
def home():
    if request.method == "POST":
        url = request.form["url"]

        filename = f"{uuid.uuid4()}.mp4"
        filepath = f"downloads/{filename}"

        ydl_opts = {
            "outtmpl": filepath,
            "format": "mp4",
            "quiet": True
        }

        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            ydl.download([url])

        return send_file(filepath, as_attachment=True)

    return """
    <h3>TikTok Downloader (No Watermark)</h3>
    <form method="post">
        <input name="url" placeholder="Paste link TikTok" style="width:300px" required>
        <button type="submit">Download</button>
    </form>
    """

app.run(host="0.0.0.0", port=3000)
