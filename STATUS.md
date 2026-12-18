# hnvc 지금 상태
<!-- project-knowledge 상태 문서: 날짜나 세션 이름의 절을 만들지 않는다. 아래 칸을 고쳐 쓴다. 경과는 커밋 메시지로 -->

## 지금 상태
- 종료(2026-12-18). 복원을 요청했던 한태준 님께 계속 필요한지 물었고(2026-12-17) "필요없어 정리하셔도 됩니다"라는 답을 받았다. 그래서 GitHub Pages 게시를 내리고 GitHub 저장소를 보관(archive) 처리했다. 그 전에는 2026-11-27부터 잠정 종료 상태였다.
- 회수와 재현은 끝났다. Wayback에 남은 hyundai-n-virtualcup.com 과 서브도메인(assets·api) 자료를 원본 바이트 그대로 받아 `hnvc-rescue/`에 두었고(목록·해시는 `manifest.csv`), 그것으로 다시 세운 복제본을 https://tsusaikang.github.io/hnvc/ 에 게시했었다(2026-12-18 게시 중단, 사이트 파일은 `docs/`에 그대로 있다). 멈춘 백엔드 API는 브라우저 안 목업(`docs/mock-api.js`)이 아카이브에 남은 응답으로 대신한다.
- 확보하지 못한 것: 로그인, 리더보드, 참가자 명단·랩타임·경기 결과. 로그인 뒤에 있던 데이터라 어떤 아카이브에도 없고 멈춘 백엔드 서버에만 있다. 되찾으려면 호스팅 계정이나 운영 주체의 백업이 필요하다.
- 차량 모드 zip(Elantra N TC)은 GitHub 파일 크기 제한(100MB)을 넘어 게시본에는 없고 `hnvc-rescue/`에만 있다.
- 게시 중단 전 게시본에서 열리지 않던 링크(2026-12-12, 게시 주소에서 브라우저로 확인): 한국어 화면의 규정 PDF 링크는 `Regulations_v1_kr.pdf`를 가리키는데 회수본에는 영문판 `Regulations_v1.pdf`만 있어 404다. 쿠키 배너의 「이용 약관」 링크는 `/hnvc`가 빠진 `/terms`라 404다. 차량 모드 zip 링크도 위 이유로 404다. 홈·대회 형식·사진·로그인·약관·개인정보 화면은 열린다.

## 열린 항목
- 없다(종료). 재개하면 위 「열리지 않던 링크」 세 가지를 어떻게 할지(영문 PDF로 연결, `/terms` 경로 보정, zip 링크 처리) 정한다.

## 다음 시작점
재개할 때: GitHub 저장소 Settings에서 보관을 풀고(Unarchive), 다시 게시하려면 Settings > Pages에서 `main` 브랜치 `/docs`로 게시한다. 이 기기 폴더가 남아 있으면 그대로 쓰고, 없으면 저장소를 내려받는다. 단 회수 원본 `hnvc-rescue/`와 `site-rebuild/`는 Git에 없고 이 기기에만 있으니 폴더를 지우지 않는다. 그다음 `python3 tools/pk_docs.py`를 돌리고, 재개 이유를 사용자에게 들은 뒤 이 문서의 칸부터 고친다.

## 계속 유효한 결정
- 회수 원본(`hnvc-rescue/`)과 중간 산출물(`site-rebuild/`)은 Git에 넣지 않고 이 기기에만 둔다 — 용량이 크고 GitHub 100MB 제한을 넘는 파일이 있다. 근거: `.gitignore`
- 아카이브 크롤러 잔재(`docs/.well-known/`, `docs/globalconfig__t=*.json`)는 실체 없는 SPA 기본 응답이라 게시하지 않는다. 근거: `.gitignore`
- 복제본은 복구 작업 중인 사이트의 복원본으로 공개한다. 재오픈이나 정식 서비스로 내세우지 않는다. 근거: 아래 대외 상황 설명서

## 찾아볼 곳
- 대외 상황 설명서(2026-08-04, 영문·국문 검수본 병기): 현재판에서 뺐다. `git log --oneline -- recovery-brief.md`로 이력을 보고, 맨 위(삭제 커밋) 바로 아래 커밋에서 `git show <커밋>:recovery-brief.md`로 본다.
- 작업 환경 메모(Cowork 셸의 git 권한, push 방식): [CLAUDE.md](CLAUDE.md#작업-환경)
