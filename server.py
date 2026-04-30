from fastapi import FastAPI
import yt_dlp

app = FastAPI()

@app.get("/search")
def search(q: str):
    ydl_opts = {
        'format': 'bestaudio/best',
        'noplaylist': True,
        'extract_flat': True,
        'quiet': True,
        # 💡 [추가된 부분] 봇 차단 회피용 쿠키 파일 경로 지정
        'cookiefile': 'cookies.txt', 
    }
    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        info = ydl.extract_info(f"ytsearch5:{q}", download=False)
        results = []
        for entry in info['entries']:
            results.append({
                "title": entry.get('title'),
                "videoId": entry.get('id'),
                "uploader": entry.get('uploader', 'Unknown'),
                "thumbnail": entry.get('thumbnails', [{'url': ''}])[0]['url'] if entry.get('thumbnails') else ''
            })
        return {"items": results}

@app.get("/stream/{video_id}")
def get_stream(video_id: str):
    ydl_opts = {
        'format': 'bestaudio/best',
        'quiet': True,
        # 💡 [추가된 부분] 봇 차단 회피용 쿠키 파일 경로 지정
        'cookiefile': 'cookies.txt',
    }
    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        info = ydl.extract_info(video_id, download=False)
        return {"url": info.get('url')}