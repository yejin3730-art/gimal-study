# 기말 공부방

- `src/subjects.json`: 과목 목록 (id, 이름, 색, 강의 수)
- `src/<과목id>/NN.json`: 강의별 정리 (summary, concepts, code, tips, quiz, notes, missing)
- `build.py`: `python3 build.py` → `data/`에 사이트용 데이터 생성
- `index.html`: 사이트 (data/subjects.json과 data/<과목id>.json을 읽음)

## 과목 추가
1. `src/subjects.json`에 한 줄 추가 (예: `{"id":"stat","name":"통계학개론","short":"통계","color":"#13795b","dark":"#5fd3a3","total":15}`)
2. `src/stat/01.json`~`15.json` 작성 (기존 파일과 같은 형식, 없는 강의는 비워 두면 '자료 없음'으로 표시)
3. `python3 build.py` 후 git push (GitHub Pages가 자동 갱신)
