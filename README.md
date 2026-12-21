# rokey2_1

스터디 활동 기록과 학습 자료 모음을 함께 관리하는 저장소입니다.

## 구성

- `index.html`: 메인 페이지 (스터디 활동 기록 + 학습 자료 모음)
- `activities.json`: 스터디 활동 기록 데이터
- `html모음집/`: 학습용 HTML 자료 모음
- `html모음집/resources.json`: 메인 페이지의 "학습 자료 모음" 목록 데이터
- `Report/`: 스터디 보고서 파일
- `Practice/`: 실습 자료

## 운영 방법

### 1) 스터디 활동 기록 추가
1. `index.html`을 열어 날짜/인원/내용/보고서 링크를 입력합니다.
2. `기록 추가` 후 `JSON 다운로드`를 누릅니다.
3. 다운로드한 `activities.json`을 저장소 루트의 `activities.json`에 반영(커밋)합니다.

### 2) 학습 자료(HTML) 추가
1. 새 HTML 파일을 `html모음집/` 폴더에 추가합니다.
2. `main`에 push되면 GitHub Actions가 `html모음집/resources.json`을 자동 갱신합니다(워크플로: `.github/workflows/sync-html-resources.yml`).
3. 로컬에서 바로 갱신하려면 아래 명령을 실행합니다.

```bash
python3 scripts/sync_html_resources.py
```

4. 메인 페이지(`index.html`)의 "학습 자료 모음" 섹션은 `resources.json`을 읽어 자동 표시됩니다.

`resources.json` 항목 형식(수동 편집 시 참고):
```json
{
  "category": "분류명",
  "title": "자료 제목",
  "path": "html모음집/파일명.html",
  "description": "자료 설명",
  "tags": ["태그1", "태그2"]
}
```

## 참고
- `index.html`의 기록 추가는 브라우저 임시 저장(localStorage) 방식이며, 공유를 위해서는 `activities.json` 반영이 필요합니다.
- GitHub Pages로 배포하면 폴더 내 HTML 자료를 바로 웹에서 열 수 있습니다.
