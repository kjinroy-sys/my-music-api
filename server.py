from fastapi import FastAPI
import yt_dlp

app = FastAPI()

# 1. 검색 API (ytsearch5: 검색어 -> 상위 5개 결과만 빠르게 가져옴)
@app.get("/search")
def search(q: str):
    ydl_opts = {
        'format': 'bestaudio/best',
        'noplaylist': True,
        'extract_flat': True, # 실제 영상을 다운받지 않고 정보만 빠르게 파싱
        'quiet': True
    }
    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        # 유튜브 검색 실행
        info = ydl.extract_info(f"ytsearch5:{q}", download=False)
        results = []
        for entry in info['entries']:
            results.append({
                "title": entry.get('title'),
                "videoId": entry.get('id'),
                "uploader": entry.get('uploader', 'Unknown'),
                # 썸네일이 여러 개일 경우 첫 번째 고화질 URL 가져오기
                "thumbnail": entry.get('thumbnails', [{'url': ''}])[0]['url'] if entry.get('thumbnails') else ''
            })
        return {"items": results}

# 2. 오디오 스트림 추출 API (비디오 ID를 받아서 실제 재생 가능한 URL 반환)
@app.get("/stream/{video_id}")
def get_stream(video_id: str):
    ydl_opts = {
        'format': 'bestaudio/best', # 오디오 전용 최고 음질
        'quiet': True,
    }
    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        info = ydl.extract_info(video_id, download=False)
        return {"url": info.get('url')}