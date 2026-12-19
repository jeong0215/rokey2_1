# HTML 학습 자료 모음집

ROKEY 학습용 HTML 자료입니다.

- 메인 페이지(`../index.html`)의 "학습 자료 모음"에서 이 폴더의 자료를 분류/검색해서 볼 수 있습니다.
- 새 HTML 파일을 이 폴더에 추가하면, `main` 반영 시 GitHub Actions가 `resources.json`을 자동 갱신하도록 설정되어 있습니다.
- 로컬에서 수동 갱신이 필요하면 저장소 루트에서 `python3 scripts/sync_html_resources.py`를 실행하세요.
- 자동 생성 시 기존 항목의 `title/category/description/tags`는 유지되고, 새 파일만 기본값으로 추가됩니다(필요 시 `resources.json`에서 직접 다듬을 수 있음).
