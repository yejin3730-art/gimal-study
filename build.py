"""기말 공부방 데이터 빌드.
src/subjects.json(과목 목록)과 src/<과목id>/NN.json(강의별 정리)을 읽어
site/data/subjects.json, site/data/<과목id>.json을 만든다.
과목 추가: src/subjects.json에 한 줄 추가 + src/<id>/ 폴더에 NN.json 작성 후 python3 build.py
"""
import json, os, glob
ROOT = os.path.dirname(os.path.abspath(__file__))
subs = json.load(open(os.path.join(ROOT, 'src', 'subjects.json'), encoding='utf-8'))
out = os.path.join(ROOT, 'data')
os.makedirs(out, exist_ok=True)
for s in subs:
    lec = {}
    for f in glob.glob(os.path.join(ROOT, 'src', s['id'], '*.json')):
        d = json.load(open(f, encoding='utf-8'))
        lec[d['no']] = d
    rows = []
    for n in range(1, s['total'] + 1):
        rows.append(lec.get(n, {"no": n, "title": "자료 없음", "absent": True,
                                "missing": "이 강의는 전사본과 강의자료가 모두 없어 정리하지 못했습니다."}))
    s['count'] = sum(1 for r in rows if not r.get('absent'))
    s['quizCount'] = sum(len(r.get('quiz', [])) for r in rows)
    json.dump({"id": s['id'], "lectures": rows}, open(os.path.join(out, s['id'] + '.json'), 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
    print(s['id'], s['count'], 'lectures', s['quizCount'], 'questions')
json.dump(subs, open(os.path.join(out, 'subjects.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
