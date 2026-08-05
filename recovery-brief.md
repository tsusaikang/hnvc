# Hyundai N Virtual Cup — What Happened, and What We Got Back

*4 August 2026*

---

## EN

### Short version

The website didn't lose its data — **its backend server simply stopped existing.** The public site is still up and still being paid for, but everything that had to be fetched from a server — photos, records, leaderboards — comes back empty.

We could not wait for the vendor to answer, so we went and recovered what we could ourselves. **588 files, 904 MB, including 423 event photographs at full resolution.** Then we rebuilt a working copy of the site around them. It's online now, private, and you can click through it.

### What actually broke

The site was never one system. It was assembled across four or five different providers, and only some of them went dark.

| Part | Where it lives | State |
|---|---|---|
| The website you see | AWS (S3 + CloudFront) | **Working**, still being billed |
| API / admin / upload | Behind Cloudflare, origin unknown | **Dead** — the server doesn't answer at all |
| Photo storage | Behind Cloudflare | **Misconfigured** — the DNS record points at a private address unreachable from the internet |
| Email | Google Workspace + Mailgun | Working |
| Domain | GoDaddy, behind a privacy proxy | **Expires 7 October 2026** |

Two things are worth being precise about:

**It is not a database failure.** Three services — API, admin panel and upload — all stopped answering at the same moment. If only the database had broken, the server would still be running and would return an error message. Instead there is nothing there at all. The machine is gone, or suspended.

**The photos are a separate, smaller problem.** The photo URLs are still hard-coded into the site's own code. The storage address in Cloudflare's DNS was simply set to a private IP. If someone gets access to that Cloudflare account, this may be a one-line fix.

### When it happened

Using the Internet Archive we narrowed it down:

- **18 October 2025** — photos still loading normally
- **3 February 2026** — first confirmed failure

So the server went down somewhere in that window. That's a useful question to put to whoever was operating it: *what changed between late October and January?*

### The ownership problem

The domain is registered through GoDaddy behind **Domains By Proxy**, a paid service whose entire purpose is to replace the owner's name, email and address with the proxy company's. From outside, there is no method — none — of finding out who holds it. Only GoDaddy knows.

The same goes for the Cloudflare, AWS and Google Workspace accounts. Nobody on our side has credentials to any of them.

One clue did surface. The archived tournament data references **`update.squareonesoft.com`** for car and livery assets, which suggests the competition platform itself was SquareOne Soft's product rather than something built from scratch.

### What we recovered

All of this came from the Internet Archive, without anyone's cooperation:

| Content | Count |
|---|---|
| World Final photographs | **294** — full resolution, 7008 × 4672, 482 MB |
| ADAC Sim Racing Expo photographs | **129** |
| Car mod (Elantra N TC v1.3) | 1 — 129.7 MB, archive verified intact |
| Official regulations PDF | 1 — 36 pages |
| News articles and banner data | Full text, as JSON |
| Complete website build | 160 files — code, fonts, images, styling |

The World Final photos are the surprise. They aren't web-optimised thumbnails; they're **essentially the master files**, straight off a Sony A7 IV.

### What we could not recover, and won't

**Participant accounts, lap times and final standings are gone from our reach.** That data sat behind a login, so no crawler could ever reach it. The archived tournament record has the full configuration — stages, tracks, weather, damage settings, eligible cars — but the participant list and race results are empty arrays.

That data exists only on the server that stopped answering. Recovering it needs either the hosting account or a backup from whoever operated it.

### What we built

Rather than just hold a folder of files, we rebuilt the site so you can actually look at it.

- The original frontend runs as it always did
- A small piece of JavaScript intercepts the calls that used to go to the dead backend and answers them from the archived data
- The photos are served from the recovered files
- It's deployed on a private GitHub Pages site

**Live pages:** home, series overview, photo gallery (423 images), terms, privacy policy — all rendering with the original design, fonts and multilingual text.

**Empty by necessity:** login, leaderboard, participant lists. There is no data behind them and there never will be, unless the original server is recovered.

### On how this was done

Worth saying plainly, because it changes what's reasonable to expect next time.

All of the above — the infrastructure investigation, identifying the exact failure mode, narrowing the outage window, writing the recovery tooling, pulling 904 MB down, rebuilding the site, patching the compiled JavaScript so it runs at a different URL, and deploying it — was done **in a single working session, by one person working with an AI assistant.**

The tooling is four small Python files. No frameworks, no infrastructure, no budget. The parts that would normally take a specialist days — reading minified production JavaScript to find the API endpoints, diagnosing why the router broke under a subpath, writing a browser-side mock of a dead API — were the fastest parts.

The point isn't that the AI is clever. It's that **the cost of "let's just go find out ourselves" has collapsed.** We spent this session doing what would previously have been budgeted as a small project, and we did it while still waiting for a reply to an email.

### Where this leaves you

**Recovered and safe:** all public photography, the car mod, the regulations, the news content, the complete site design. None of this depends on anyone's cooperation any more.

**Still needed from whoever operated the platform:**

1. Which provider hosted the backend, and whether any backup or snapshot survives
2. Access to the Cloudflare account — this alone may bring the live photos back
3. The domain, before **7 October 2026.** If that date passes unattended, the address is released and anyone can register it
4. The participant database, if it still exists anywhere

**One caution.** The ADAC photographs carry an embedded copyright credit to the photographer **Felix Froehlich** in their EXIF metadata. Before these are republished anywhere public, that licensing needs checking. It's why the rebuilt site is private for now.

---

## KR (검수용)

### 짧게

데이터가 사라진 게 아니라 **백엔드 서버가 통째로 없어졌습니다.** 홈페이지 화면은 지금도 살아 있고 요금도 계속 나가고 있는데, 서버에서 꺼내와야 하는 것 — 사진, 기록, 순위 — 은 전부 빈 채로 옵니다.

대행사 회신을 기다릴 수 없어 직접 회수했습니다. **588개 파일, 904MB, 그중 행사 사진 423장이 원본 해상도입니다.** 그리고 그걸로 사이트를 다시 만들었습니다. 지금 비공개로 올라가 있고, 클릭해서 둘러볼 수 있습니다.

### 실제로 뭐가 고장났나

이 사이트는 하나의 시스템이 아니었습니다. 네다섯 개 업체에 나뉘어 있었고, 그중 일부만 꺼졌습니다.

| 구성 | 어디에 | 상태 |
|---|---|---|
| 눈에 보이는 홈페이지 | AWS (S3 + CloudFront) | **정상**, 요금 계속 나감 |
| API / 관리자 / 업로드 | Cloudflare 뒤, 오리진 불명 | **사망** — 서버가 아예 응답 없음 |
| 사진 저장소 | Cloudflare 뒤 | **설정 오류** — DNS가 인터넷에서 도달 불가한 사설 주소를 가리킴 |
| 메일 | Google Workspace + Mailgun | 정상 |
| 도메인 | GoDaddy, 명의 가림 | **2026년 10월 7일 만료** |

두 가지는 정확히 짚어야 합니다.

**DB 장애가 아닙니다.** API·관리자·업로드 세 개가 동시에 응답을 멈췄습니다. DB만 상했다면 서버는 살아서 에러 메시지라도 돌려줍니다. 지금은 아무것도 없습니다. 서버가 삭제됐거나 정지된 겁니다.

**사진은 성격이 다른, 더 작은 문제입니다.** 사진 주소는 사이트 코드 안에 그대로 박혀 있습니다. Cloudflare DNS의 저장소 주소가 사설 IP로 잘못 설정돼 있을 뿐입니다. Cloudflare 계정 접근권만 얻으면 한 줄 고쳐서 될 수도 있습니다.

### 언제 일어났나

인터넷 아카이브로 구간을 좁혔습니다.

- **2025년 10월 18일** — 사진 정상
- **2026년 2월 3일** — 사망 확인 첫 기록

그 사이에 내려갔습니다. 운영 주체에게 물을 질문은 이겁니다 — *작년 10월 말에서 1월 사이에 뭐가 바뀌었나?*

### 소유권 문제

도메인은 GoDaddy에 **Domains By Proxy**를 걸고 등록돼 있습니다. 소유자의 이름·이메일·주소를 프록시 회사 정보로 덮어씌우는 유료 서비스입니다. 외부에서 알아낼 방법은 없습니다. GoDaddy만 압니다.

Cloudflare, AWS, Google Workspace도 마찬가지입니다. 우리 쪽에 자격증명이 하나도 없습니다.

단서 하나는 나왔습니다. 아카이브된 대회 데이터가 차량·스킨 리소스를 **`update.squareonesoft.com`**에서 가져오고 있습니다. 대회 플랫폼 자체가 처음부터 만든 게 아니라 SquareOne Soft 제품이었을 가능성을 시사합니다.

### 회수한 것

전부 인터넷 아카이브에서, 누구의 협조도 없이 가져온 것입니다.

| 내용 | 수량 |
|---|---|
| 월드파이널 사진 | **294장** — 원본 해상도 7008 × 4672, 482MB |
| ADAC Sim Racing Expo 사진 | **129장** |
| 차량 모드 (Elantra N TC v1.3) | 1개 — 129.7MB, 압축 무결성 확인 |
| 공식 규정 PDF | 1개 — 36페이지 |
| 뉴스 본문·배너 데이터 | JSON 전문 |
| 웹사이트 빌드 전체 | 160개 — 코드·폰트·이미지·스타일 |

월드파이널 사진이 뜻밖입니다. 웹용 축소본이 아니라 Sony A7 IV에서 바로 나온 **사실상 마스터 파일**입니다.

### 회수 못 한 것, 앞으로도 못 할 것

**참가자 계정, 랩타임, 최종 순위는 우리 손이 닿지 않습니다.** 로그인 뒤에 있던 데이터라 어떤 크롤러도 도달할 수 없었습니다. 아카이브된 대회 레코드에는 구성 정보(스테이지·트랙·날씨·데미지 설정·출전 차량)가 전부 들어 있지만, 참가자 명단과 경기 결과는 빈 배열입니다.

그 데이터는 응답을 멈춘 그 서버에만 있습니다. 되찾으려면 호스팅 계정이나 운영 주체의 백업이 필요합니다.

### 만든 것

파일 폴더만 들고 있기보다, 실제로 볼 수 있게 사이트를 다시 세웠습니다.

- 원본 프런트엔드가 예전 그대로 돌아갑니다
- 작은 자바스크립트가, 죽은 백엔드로 가던 요청을 가로채 아카이브 데이터로 응답합니다
- 사진은 회수한 파일에서 나갑니다
- 비공개 GitHub Pages에 배포돼 있습니다

**살아나는 페이지**: 메인, 시리즈 개요, 사진 갤러리(423장), 이용약관, 개인정보처리방침 — 원본 디자인·폰트·다국어 그대로.

**어쩔 수 없이 비는 것**: 로그인, 리더보드, 참가자 목록. 원본 서버를 되찾지 않는 한 채울 데이터가 없습니다.

### 어떻게 했는지에 대해

다음번에 뭘 기대할 수 있는지가 달라지므로, 분명히 적어 둡니다.

위의 전부 — 인프라 조사, 정확한 장애 원인 규명, 장애 구간 특정, 회수 도구 작성, 904MB 내려받기, 사이트 재구성, 다른 주소에서 돌게 하려고 컴파일된 자바스크립트를 패치한 것, 그리고 배포까지 — **한 사람이 AI와 함께 한 세션 만에 했습니다.**

도구는 파이썬 파일 네 개가 전부입니다. 프레임워크도, 인프라도, 예산도 없습니다. 보통 전문가가 며칠 걸릴 부분 — 압축된 운영 자바스크립트를 읽어 API 엔드포인트를 찾아내고, 하위 경로에서 라우터가 깨진 이유를 진단하고, 죽은 API를 브라우저 안에서 흉내 내는 코드를 쓰는 것 — 이 오히려 가장 빨랐습니다.

요점은 AI가 똑똑하다는 게 아닙니다. **"그냥 우리가 직접 알아보자"의 비용이 무너졌다**는 겁니다. 예전 같으면 작은 프로젝트로 잡고 예산을 세웠을 일을, 메일 답장을 기다리는 동안 끝냈습니다.

### 그래서 지금 상황

**확보 완료, 안전함**: 공개된 사진 전부, 차량 모드, 규정, 뉴스 콘텐츠, 사이트 디자인 일체. 더 이상 누구의 협조에도 매여 있지 않습니다.

**운영 주체로부터 여전히 필요한 것**:

1. 백엔드가 어느 사업자에 있었는지, 백업이나 스냅샷이 남아 있는지
2. Cloudflare 계정 접근권 — 이것만으로 사진이 되살아날 수 있습니다
3. 도메인, **2026년 10월 7일 이전에.** 이 날짜를 그냥 넘기면 주소가 시장에 풀려 아무나 가져갈 수 있습니다
4. 참가자 데이터베이스, 어딘가에 아직 남아 있다면

**주의 하나.** ADAC 사진에는 촬영자 **Felix Froehlich**의 저작권 표기가 EXIF에 박혀 있습니다. 공개된 곳에 다시 게시하기 전에 라이선스를 확인해야 합니다. 재현본을 지금 비공개로 둔 이유입니다.
