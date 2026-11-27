# hnvc 지금 상태
<!-- project-knowledge 상태 문서: 날짜나 세션 이름의 절을 만들지 않는다. 아래 칸을 고쳐 쓴다. 경과는 커밋 메시지로 -->

## 지금 상태
- 회수와 재현은 끝났다. Wayback에 남은 hyundai-n-virtualcup.com 과 서브도메인(assets·api) 자료를 원본 바이트 그대로 받아 `hnvc-rescue/`에 두었고(목록·해시는 `manifest.csv`), 그것으로 다시 세운 복제본을 https://tsusaikang.github.io/hnvc/ 에 게시했다. 멈춘 백엔드 API는 브라우저 안 목업(`docs/mock-api.js`)이 아카이브에 남은 응답으로 대신한다.
- 확보하지 못한 것: 로그인, 리더보드, 참가자 명단·랩타임·경기 결과. 로그인 뒤에 있던 데이터라 어떤 아카이브에도 없고 멈춘 백엔드 서버에만 있다. 되찾으려면 호스팅 계정이나 운영 주체의 백업이 필요하다.
- 차량 모드 zip(Elantra N TC)은 GitHub 파일 크기 제한(100MB)을 넘어 게시본에는 없고 `hnvc-rescue/`에만 있다.
- 위 내용은 2026-08-05까지 저장소에 남은 작업으로 적었다. 그 뒤의 진행은 아직 반영되지 않았다.

## 열린 항목
- 2026-08-05 이후 진행 확인: 8월에 기다리던 메일 답신이 왔는지, 이 프로젝트의 다음 작업이 무엇인지. 사용자에게 듣고 이 문서의 칸을 고친다.

## 다음 시작점
`python3 tools/pk_docs.py`를 돌리고, 열린 항목을 사용자에게 먼저 확인한다.

## 계속 유효한 결정
- 회수 원본(`hnvc-rescue/`)과 중간 산출물(`site-rebuild/`)은 Git에 넣지 않고 이 기기에만 둔다 — 용량이 크고 GitHub 100MB 제한을 넘는 파일이 있다. 근거: `.gitignore`
- 아카이브 크롤러 잔재(`docs/.well-known/`, `docs/globalconfig__t=*.json`)는 실체 없는 SPA 기본 응답이라 게시하지 않는다. 근거: `.gitignore`
- 복제본은 복구 작업 중인 사이트의 복원본으로 공개한다. 재오픈이나 정식 서비스로 내세우지 않는다. 근거: 아래 대외 상황 설명서

## 찾아볼 곳
- 대외 상황 설명서(2026-08-04, 영문·국문 검수본 병기): 현재판에서 뺐다. `git log --oneline -- recovery-brief.md`로 이력을 보고, 맨 위(삭제 커밋) 바로 아래 커밋에서 `git show <커밋>:recovery-brief.md`로 본다.
- 작업 환경 메모(Cowork 셸의 git 권한, push 방식): [CLAUDE.md](CLAUDE.md#작업-환경)
