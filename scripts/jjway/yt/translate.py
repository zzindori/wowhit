"""영상 제목 미리 번역(2026-11-30) — 엑사원(K-EXAONE 2.5, 무료 API)으로 외국어 제목을 한국어로 바꿔 영상 파일에 `tko`로 넣음.

예전엔 게임에서 🌐을 누를 때 각자 Gemini 키로 번역(키 없으면 구글 번역 페이지) → 이제 파일에 있으면 키 없이 바로.
- 공개된 유튜브 제목만 보냄(엑사원 약관상 입력이 학습에 쓰일 수 있어 개인 정보는 절대 안 보냄).
- `tkf` = 번역한 원래 제목. refresh.py가 제목을 새로 받아 바뀌면 다시 번역.
- export.py는 영상 목록을 새로 만들며 tko를 안 옮기므로 export 뒤엔 이걸 다시 돌림(refresh.sh에도 넣음).
- 엑사원 1초 1번 · 답이 느림(25개 한 번에 약 30~60초). 실패해도 파일은 그대로(다음에 다시).

돌리기: python3 translate.py [도시id …] [--dry]   (없으면 전부)
"""
import glob
import json
import os
import re
import sys
import time
import urllib.request

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'public', 'games', 'jjway', 'yt')
KEY = [l.split('=', 1)[1].strip() for l in open(os.path.expanduser('~/.secrets/exaone.env')) if l.startswith('EXAONE_API_KEY=')][0]
N = 20
PROMPT = ('다음은 일본 여행·맛집 유튜브 영상 제목들이에요. 각각 자연스러운 한국어로 번역하세요(뜻 번역). '
          '가게·지명·역 이름은 한글 표기(예: 高松→다카마쓰, うどん→우동), 【】·！·이모지·해시태그는 살리고, 없는 말은 더하지 마세요. '
          '입력과 같은 개수·같은 순서의 JSON 문자열 배열만 출력하세요.\n')
_last = [0.0]


def exa(texts):
    w = 1.2 - (time.time() - _last[0])
    if w > 0:
        time.sleep(w)
    _last[0] = time.time()
    body = {'model': 'k-exaone_v2.5', 'messages': [{'role': 'user', 'content': PROMPT + json.dumps(texts, ensure_ascii=False)}]}
    r = urllib.request.Request('https://api.exaone.ai/v1/chat/completions', json.dumps(body).encode(),
                               {'Content-Type': 'application/json', 'Authorization': 'Bearer ' + KEY})
    d = json.load(urllib.request.urlopen(r, timeout=240))
    s = d['choices'][0]['message']['content'] or ''
    m = re.search(r'\[.*\]', s, re.S)
    arr = json.loads(m.group(0)) if m else []
    if not isinstance(arr, list) or len(arr) != len(texts):
        raise ValueError(f'개수가 안 맞음 {len(arr)} / {len(texts)}')
    return [str(x).strip() for x in arr]


def foreign(t):
    return not re.search(r'[가-힣]', t)


def main(args):
    dry = '--dry' in args
    cities = [a for a in args if not a.startswith('--')]
    files = sorted(glob.glob(os.path.join(ROOT, '*.json')))
    if cities:
        files = [f for f in files if os.path.basename(f)[:-5] in cities]
    total = done = fail = 0
    for path in files:
        d = json.load(open(path))
        todo = [v for v in d['videos'] if foreign(v['title']) and (not v.get('tko') or v.get('tkf') != v['title'])]
        total += len(todo)
        if dry or not todo:
            print(f"{os.path.basename(path)}: 번역할 제목 {len(todo)}")
            continue
        changed = False
        for i in range(0, len(todo), N):
            part = todo[i:i + N]
            for tr in range(2):
                try:
                    ko = exa([v['title'] for v in part])
                    break
                except Exception as e:  # noqa: BLE001 — 한 번 더, 그래도 안 되면 다음에
                    ko = None
                    print('  실패', type(e).__name__, str(e)[:80])
                    time.sleep(3)
            if not ko:
                fail += len(part)
                continue
            for v, k in zip(part, ko):
                if k and re.search(r'[가-힣]', k):
                    v['tko'], v['tkf'] = k, v['title']; done += 1; changed = True
                else:
                    fail += 1
        if changed:
            json.dump(d, open(path, 'w'), ensure_ascii=False, separators=(',', ':'))
        print(f"{os.path.basename(path)}: {len(todo)}개 중 번역 {sum(1 for v in todo if v.get('tkf') == v['title'])}", flush=True)
    print(f'합계 {total} · 번역 {done} · 실패 {fail}')
    return 0 if not fail else 1


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
