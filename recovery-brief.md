# A Working Replica of the Hyundai N Virtual Cup Site

*4 August 2026*

---

## EN

### What this is

We pulled everything the Internet Archive had ever captured of `hyundai-n-virtualcup.com` — **588 files, 904 MB** — and rebuilt it into a running copy of the website.

Not a folder of recovered files. **The actual site, working, in a browser.**

### Why we made it a website

Because a folder of 588 files tells you nothing about what you actually have.

A site tells you immediately. **Click through it: whatever renders is data we've secured. Whatever comes up empty is data still missing.** No spreadsheet, no inventory, no cross-checking. You just look.

**Renders — we have this**

- Home, series overview, formats, terms, privacy policy
- Photo gallery — **423 images**: 294 from the World Final at full resolution (7008 × 4672, straight off the camera), 129 from the ADAC Sim Racing Expo
- News articles, banners, official regulations PDF, the Elantra N TC car mod
- The original design, fonts and multilingual text, exactly as it was

**Empty — we don't have this, and can't get it from the archive**

- Login
- Leaderboards
- Participant lists, lap times, race results

That last group all sat behind a login. No crawler could ever reach it, so no archive has it. It exists only on the backend server that stopped responding — recovering it needs the hosting account or a backup from whoever operated the platform.

The tournament record we *did* recover is a good illustration: it has the complete configuration — stages, tracks, weather, damage settings, eligible cars — but the participant array is empty. You can see exactly where the line falls.

### How it runs

The original site is a React application that fetched everything from a backend that no longer answers. So:

- the original frontend runs untouched
- a small piece of JavaScript intercepts the calls that used to go to the dead backend and answers them from the archived data
- the photos are served from the recovered files

It's deployed as a private site. Nothing is public.

### The part worth noticing

Everything above — pulling the archive, writing the recovery tooling, rebuilding the site, deploying it — was done **in one working session, by one person, working with an AI.**

The tooling is four small Python files. No team, no infrastructure, no budget.

And the genuinely hard parts turned out to be the fast parts:

- reading compiled, minified production JavaScript to find every API endpoint the site had used
- discovering that the bundler had stripped out the router option we needed, and patching the compiled code to put it back
- writing a browser-side stand-in for an API that no longer exists

Two years ago, "let's rebuild the dead site ourselves from web archives so we can see what we've got" is not a sentence anyone would have said out loud. It would have been scoped as a project, staffed, and quoted. **We did it while waiting for a reply to an email.**

That's the real finding here. Not the files — the fact that going and finding out for yourself now costs almost nothing.

---

## KR (검수용)

### 이게 뭔가

인터넷 아카이브에 남아 있던 `hyundai-n-virtualcup.com` 자료를 전부 긁어왔습니다 — **588개 파일, 904MB.** 그리고 그걸로 돌아가는 웹사이트를 다시 만들었습니다.

회수한 파일 폴더가 아니라, **실제로 브라우저에서 동작하는 사이트**입니다.

### 왜 웹사이트 형태로 만들었나

588개 파일이 폴더에 있어 봐야 우리가 뭘 확보했는지 알 수가 없기 때문입니다.

사이트로 보면 즉시 알 수 있습니다. **눌러보면 됩니다. 화면이 뜨면 확보한 데이터, 비어 있으면 아직 못 구한 데이터입니다.** 목록표도, 대조 작업도 필요 없습니다. 그냥 보면 됩니다.

**뜨는 것 — 확보한 것**

- 메인, 시리즈 개요, 포맷, 이용약관, 개인정보처리방침
- 사진 갤러리 **423장**: 월드파이널 294장은 원본 해상도(7008 × 4672, 카메라에서 바로 나온 것), ADAC Sim Racing Expo 129장
- 뉴스 기사, 배너, 공식 규정 PDF, Elantra N TC 차량 모드
- 원본 디자인·폰트·다국어 텍스트 그대로

**비는 것 — 못 구했고, 아카이브에서는 구할 수 없는 것**

- 로그인
- 리더보드
- 참가자 명단, 랩타임, 경기 결과

마지막 묶음은 전부 로그인 뒤에 있던 것입니다. 어떤 크롤러도 도달할 수 없었으니 어떤 아카이브에도 없습니다. 응답을 멈춘 백엔드 서버에만 있고, 되찾으려면 호스팅 계정이나 운영 주체의 백업이 필요합니다.

회수된 대회 레코드가 그 경계를 잘 보여줍니다. 구성 정보는 전부 있습니다 — 스테이지, 트랙, 날씨, 데미지 설정, 출전 차량. 그런데 참가자 배열은 비어 있습니다. 선이 어디 그어져 있는지가 그대로 보입니다.

### 어떻게 돌아가나

원본 사이트는 React 애플리케이션이고, 모든 데이터를 지금은 응답하지 않는 백엔드에서 받아왔습니다. 그래서:

- 원본 프런트엔드는 손대지 않고 그대로 돌리고
- 작은 자바스크립트가, 죽은 백엔드로 가던 요청을 가로채 아카이브 데이터로 응답하고
- 사진은 회수한 파일에서 나갑니다

비공개로 배포돼 있습니다. 공개된 것은 없습니다.

### 짚어둘 만한 부분

위의 전부 — 아카이브 회수, 도구 작성, 사이트 재구성, 배포까지 — 를 **한 사람이 AI와 함께 한 세션 만에** 했습니다.

도구는 파이썬 파일 네 개가 전부입니다. 팀도, 인프라도, 예산도 없었습니다.

그리고 정작 어려운 부분이 가장 빨랐습니다.

- 컴파일·압축된 운영 자바스크립트를 읽어 사이트가 쓰던 API 엔드포인트를 전부 찾아낸 것
- 번들러가 우리에게 필요한 라우터 옵션을 통째로 제거해 버린 걸 발견하고, 컴파일된 코드를 패치해 되살린 것
- 더 이상 존재하지 않는 API를 브라우저 안에서 대신하는 코드를 쓴 것

2년 전이었다면 "죽은 사이트를 웹 아카이브로 직접 복원해서 우리가 뭘 가졌는지 확인해 보자"는 말은 입 밖에 내지도 않았을 겁니다. 프로젝트로 잡고, 사람 붙이고, 견적을 받았을 일입니다. **우리는 메일 답장을 기다리는 동안 끝냈습니다.**

이게 진짜 소득입니다. 파일이 아니라, **직접 알아보는 비용이 이제 거의 0에 가까워졌다**는 사실이요.
