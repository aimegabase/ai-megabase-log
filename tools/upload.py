"""AI Megabase uploader (internal tool, single channel).
Uploads one finished video file to the owner's own YouTube channel as a private/scheduled video
using the YouTube Data API v3 resumable upload (videos.insert).

usage: python upload.py <video.mp4> <meta.json>
meta.json: {"title": "...", "description": "...", "tags": [...], "categoryId": "20",
            "defaultLanguage": "ja", "publishAt": "2026-12-11T09:45:00Z"}
Auth: OAuth 2.0 (installed app, PKCE) of the channel owner; token handled by yt.py.
"""
import json, os, sys, time, requests
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from yt import token

URL = 'https://www.googleapis.com/upload/youtube/v3/videos'
CHUNK = 64 * 1024 * 1024

def main(path, meta_path):
    m = json.load(open(meta_path, encoding='utf-8'))
    body = {'snippet': {k: m[k] for k in ('title', 'description', 'tags', 'categoryId', 'defaultLanguage') if k in m},
            'status': {'privacyStatus': 'private', 'selfDeclaredMadeForKids': False}}
    if m.get('publishAt'): body['status']['publishAt'] = m['publishAt']
    size = os.path.getsize(path)
    r = requests.post(URL, params={'uploadType': 'resumable', 'part': 'snippet,status'},
                      headers={'Authorization': 'Bearer ' + token(), 'Content-Type': 'application/json; charset=UTF-8',
                               'X-Upload-Content-Type': 'video/mp4', 'X-Upload-Content-Length': str(size)},
                      data=json.dumps(body), timeout=60)
    r.raise_for_status(); loc = r.headers['Location']
    sent = 0
    with open(path, 'rb') as f:
        while sent < size:
            f.seek(sent); data = f.read(CHUNK); end = sent + len(data) - 1
            for attempt in range(5):
                try:
                    r = requests.put(loc, data=data, timeout=600,
                                     headers={'Authorization': 'Bearer ' + token(), 'Content-Range': f'bytes {sent}-{end}/{size}'})
                    break
                except requests.RequestException:
                    time.sleep(2 ** attempt)
            else:
                sys.exit('upload failed')
            if r.status_code in (200, 201):
                print('uploaded', r.json()['id']); return r.json()['id']
            if r.status_code == 308:
                rng = r.headers.get('Range'); sent = int(rng.split('-')[1]) + 1 if rng else 0
                print(f'{sent * 100 // size}%', flush=True)
            else:
                sys.exit(f'{r.status_code} {r.text[:500]}')

if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
