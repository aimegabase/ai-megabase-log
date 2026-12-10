"""AIメガベース用 YouTube API の小さな道具（2026-10-13）
使い方:
  python3 yt.py auth-url            # 許可画面の URL を出す（PKCE の値を pkce.json に保存）
  python3 yt.py exchange <URL>      # 許可後に飛んだ http://localhost/?code=... の URL を渡す → token.json
  python3 yt.py me                  # 接続したチャンネルの確認
  python3 yt.py stats <id,...>      # 再生数など
  python3 yt.py get <id>            # タイトルと説明を表示
  python3 yt.py setdesc <id> <file> # 説明欄をファイルの中身に置き換える（タイトル・カテゴリは保持）
  python3 yt.py analytics <開始日> <終了日> [動画ID]  # 再生回数・総再生時間・平均視聴時間・維持率
"""
import json, os, sys, time, base64, hashlib, secrets, urllib.parse, requests
D = os.path.dirname(os.path.abspath(__file__))
CS = json.load(open(os.path.join(D, 'client_secret.json')))['installed']
TOK = os.path.join(D, 'token.json')
SCOPES = ['https://www.googleapis.com/auth/youtube.force-ssl',
          'https://www.googleapis.com/auth/yt-analytics.readonly']

def auth_url():
    v = secrets.token_urlsafe(64)
    ch = base64.urlsafe_b64encode(hashlib.sha256(v.encode()).digest()).rstrip(b'=').decode()
    json.dump({'verifier': v}, open(os.path.join(D, 'pkce.json'), 'w'))
    q = dict(client_id=CS['client_id'], redirect_uri='http://localhost', response_type='code',
             scope=' '.join(SCOPES), access_type='offline', prompt='consent',
             code_challenge=ch, code_challenge_method='S256')
    print(CS['auth_uri'] + '?' + urllib.parse.urlencode(q))

def exchange(url):
    code = urllib.parse.parse_qs(urllib.parse.urlparse(url).query)['code'][0]
    v = json.load(open(os.path.join(D, 'pkce.json')))['verifier']
    r = requests.post(CS['token_uri'], data=dict(code=code, client_id=CS['client_id'],
        client_secret=CS['client_secret'], redirect_uri='http://localhost',
        grant_type='authorization_code', code_verifier=v), timeout=30)
    t = r.json()
    if 'access_token' not in t: sys.exit('失敗: ' + json.dumps(t))
    t['expires_at'] = time.time() + t['expires_in'] - 60
    json.dump(t, open(TOK, 'w')); os.remove(os.path.join(D, 'pkce.json'))
    print('OK token.json を保存（refresh_token あり: %s）' % ('refresh_token' in t))

def token():
    t = json.load(open(TOK))
    if time.time() > t.get('expires_at', 0):
        r = requests.post(CS['token_uri'], data=dict(client_id=CS['client_id'], client_secret=CS['client_secret'],
            refresh_token=t['refresh_token'], grant_type='refresh_token'), timeout=30).json()
        if 'access_token' not in r: sys.exit('更新失敗: ' + json.dumps(r))
        t['access_token'] = r['access_token']; t['expires_at'] = time.time() + r['expires_in'] - 60
        json.dump(t, open(TOK, 'w'))
    return t['access_token']

def api(method, url, **kw):
    r = requests.request(method, url, headers={'Authorization': 'Bearer ' + token()}, timeout=60, **kw)
    if r.status_code >= 300: sys.exit('%d %s' % (r.status_code, r.text[:800]))
    return r.json() if r.text else {}

Y = 'https://www.googleapis.com/youtube/v3/'
def main(a):
    c = a[0]
    if c == 'auth-url': return auth_url()
    if c == 'exchange': return exchange(a[1])
    if c == 'me':
        j = api('GET', Y + 'channels', params=dict(part='snippet,statistics', mine='true'))
        for i in j.get('items', []): print(i['id'], i['snippet']['title'], json.dumps(i['statistics'], ensure_ascii=False))
    elif c == 'stats':
        j = api('GET', Y + 'videos', params=dict(part='snippet,statistics,status', id=a[1]))
        for i in j['items']: print(i['id'], i['status']['privacyStatus'], json.dumps(i['statistics']), i['snippet']['title'])
    elif c == 'get':
        i = api('GET', Y + 'videos', params=dict(part='snippet', id=a[1]))['items'][0]['snippet']
        print(i['title']); print('---'); print(i['description'])
    elif c == 'setdesc':
        it = api('GET', Y + 'videos', params=dict(part='snippet', id=a[1]))['items'][0]
        sn = it['snippet']; new = open(a[2], encoding='utf-8').read().rstrip('\n')
        body = {'id': a[1], 'snippet': {k: sn[k] for k in ('title', 'categoryId', 'tags', 'defaultLanguage', 'defaultAudioLanguage') if k in sn}}
        body['snippet']['description'] = new
        api('PUT', Y + 'videos', params=dict(part='snippet'), json=body)
        print('更新しました', a[1])
    elif c == 'analytics':
        p = dict(ids='channel==MINE', startDate=a[1], endDate=a[2],
                 metrics='views,estimatedMinutesWatched,averageViewDuration,averageViewPercentage,subscribersGained')
        if len(a) > 3: p['filters'] = 'video==' + a[3]
        else: p['dimensions'] = 'video'; p['sort'] = '-views'; p['maxResults'] = 50
        print(json.dumps(api('GET', 'https://youtubeanalytics.googleapis.com/v2/reports', params=p), ensure_ascii=False, indent=1))
main(sys.argv[1:])
