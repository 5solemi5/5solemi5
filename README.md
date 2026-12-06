<div align="center">

<img src="https://raw.githubusercontent.com/5solemi5/5solemi5/main/profile.png" alt="5solemi5's Github" width="440" />

<h3>EJ04 &nbsp;·&nbsp; AI Service Engineer &nbsp;·&nbsp; Data &amp; Backend</h3>

<p><b>데이터에서 시작해 서비스까지 만듭니다</b></p>
<p><sub>Python &nbsp;·&nbsp; FastAPI &nbsp;·&nbsp; LangGraph &nbsp;·&nbsp; Spring Boot &nbsp;·&nbsp; SQL</sub></p>

<br/>

<img src="https://img.shields.io/badge/Seoul,_Republic_of_Korea-4F46E5?style=flat-square&logo=googlemaps&logoColor=white" />
<img src="https://img.shields.io/badge/Focus-AI_·_Data_·_Backend-06B6D4?style=flat-square" />
<img src="https://komarev.com/ghpvc/?username=5solemi5&style=flat-square&color=4F46E5&label=profile+views" />

</div>

<br/>

<h2 align="center">About</h2>

<div align="center">

데이터 파이프라인과 분석에서 출발해, 지금은 <b>LLM 에이전트와 AI 서비스</b>를 백엔드까지 만듭니다.<br/>
<b>나아졌는지 숫자로 확인하기 전에는 넘기지 않습니다.</b> 고치기 전에 먼저 재고, 불리한 측정 결과도 남깁니다.<br/>
숫자와 판정은 코드가, 문장은 LLM이 맡도록 나눠 <b>LLM이 지어내지 못하는 구조</b>를 설계하는 데 관심이 많습니다.

</div>

<br/>

<h2 align="center">Tech Stack</h2>

<p align="center"><b>Language</b></p>
<p align="center"><img src="https://skillicons.dev/icons?i=java,py,ts,js" /></p>

<p align="center"><b>Backend</b></p>
<p align="center"><img src="https://skillicons.dev/icons?i=fastapi,spring,hibernate,postgres,mysql" /></p>

<p align="center"><b>Frontend</b></p>
<p align="center"><img src="https://skillicons.dev/icons?i=react,vue,nextjs,vite,tailwind" /></p>

<p align="center"><b>Data &amp; AI</b></p>
<p align="center"><img src="https://skillicons.dev/icons?i=tensorflow,sklearn" /></p>
<p align="center"><sub>LangChain · LangGraph · MCP · RAG · LightGBM · faster-whisper · MediaPipe · Airflow · Spark · dbt · DuckDB</sub></p>

<p align="center"><b>Infra &amp; Tools</b></p>
<p align="center"><img src="https://skillicons.dev/icons?i=docker,kubernetes,aws,githubactions,supabase,vercel,git" /></p>
<p align="center"><sub>pytest · Testcontainers · JUnit 5 · LangSmith</sub></p>

<br/>

<h2 align="center">Featured Projects</h2>

<table align="center">
<tr>
<td colspan="2" valign="top">

<h3 align="center">원큐(OneQ) — AI 제안 발표 리허설 코치</h3>
<p align="center"><img src="https://skillicons.dev/icons?i=py,fastapi,postgres,docker" height="32" /></p>
<p align="center"><sub>SK AX SKALA 4기 최종 프로젝트 · SKT 사내업무혁신 과제 · 5인 팀 · 2026.10–12 · <b>본인: AI 분석 엔진 담당·엔진 리뷰어</b></sub></p>

발표 영상을 제안서·RFP와 대조해 빠뜨린 메시지와 틀린 숫자를 짚어 주는 서비스입니다. 분석 엔진(FastAPI)을 처음부터 만들었습니다. '모델은 감지, 점수는 규칙 코드, LLM은 점수 변경 불가'로 설계했고, STT 4종을 비교해 글자 오류율 <b>0.9%</b> 모델을 골랐습니다. 메시지 전달 판정 90건에서 잘못된 '전달' 판정 <b>0건</b>. 직접 영상 6편을 채점해 AI가 후하다는 것(평균 오차 1.82)을 확인하고 기준표를 고쳤습니다. <sub>(팀 저장소는 과제 특성상 비공개)</sub>

</td>
</tr>
<tr>
<td width="50%" valign="top">

<h3 align="center"><a href="https://github.com/5solemi5/stacklens">StackLens</a></h3>
<p align="center"><img src="https://skillicons.dev/icons?i=py,githubactions" height="32" /></p>

SK하이닉스 AI 해커톤 2026 · <b>포트폴리오 심사·1차 예선 통과</b>. 웨이퍼맵 81만 장으로 HBM 적층 전 위험 다이를 선별합니다. 데이터 누수를 찾아 AUC 0.655→0.628로 내려가도 고친 수치로만 비교했고, 16단 양품 스택당 비용 5.3% 절감. <a href="https://stacklens-hbm.streamlit.app">데모</a>

</td>
<td width="50%" valign="top">

<h3 align="center"><a href="https://github.com/5solemi5/base-ai-agent-improved">장애 대응 AI 에이전트 개선</a></h3>
<p align="center"><img src="https://skillicons.dev/icons?i=py" height="32" /></p>

받은 에이전트를 같은 질문 9개로 먼저 재서 원인을 찾았습니다. 처리 시간 <b>269.4초 → 51.4초</b>, 조사 누락 3 → 0건, pytest 0 → 80건. LangGraph · MCP · RAG · LangSmith.

</td>
</tr>
<tr>
<td width="50%" valign="top">

<h3 align="center"><a href="https://github.com/5solemi5/spendlens">SpendLens</a></h3>
<p align="center"><img src="https://skillicons.dev/icons?i=py,fastapi,vue" height="32" /></p>

카드 내역 상담 에이전트. 금액은 코드가, 문장은 LLM이 맡게 나눠 정답 <b>2/12 → 12/12</b>, 지어낸 금액 0건, 프롬프트 토큰 94.1% 절감. 저장 조치는 사람 승인 뒤에만 실행합니다.

</td>
<td width="50%" valign="top">

<h3 align="center"><a href="https://github.com/5solemi5/reg-radar">규제 레이더</a></h3>
<p align="center"><img src="https://skillicons.dev/icons?i=nextjs,fastapi,supabase" height="32" /></p>

법령 변경이 내 업무에 주는 영향만 골라 알려 주는 Agent. 원문 대조를 통과한 인용만 보여 <b>화면 인용 일치율 100%</b>, 재현율·정밀도 50%·50% → 100%·80%.

</td>
</tr>
<tr>
<td width="50%" valign="top">

<h3 align="center"><a href="https://github.com/5solemi5/skala-shop">SKALA SHOP</a></h3>
<p align="center"><img src="https://skillicons.dev/icons?i=spring,postgres,react,docker" height="32" /></p>

재고 10개에 동시 주문 100건 → <b>95건 오버셀을 재현</b>하고 비관적 락으로 정확히 10건만 판매. 포인트는 낙관적 락+재시도로 주문 거부 9 → 0건. Testcontainers 45건.

</td>
<td width="50%" valign="top">

<h3 align="center"><a href="https://github.com/5solemi5/League-Of-Lengend_prediction">LoL 승패 예측</a></h3>
<p align="center"><img src="https://skillicons.dev/icons?i=py,tensorflow,sklearn" height="32" /></p>

Riot Games API 로 수집한 <b>하루 20만 건</b> 경기 데이터를 전처리 · 피처 엔지니어링해 승패를 예측한 딥러닝 프로젝트입니다.

</td>
</tr>
</table>

<br/>

<h2 align="center">Journey</h2>

<table align="center">
<tr><td align="center"><b>2023</b></td><td>AI소프트웨어 전공 — 이미지 처리 · Spring 웹 · NLP, KOELECTRA 리뷰 감성분석, LoL 승패 예측 딥러닝</td></tr>
<tr><td align="center"><b>2024</b></td><td>Java 서버 프로그래밍 · 프로그래머스 데이터 엔지니어링 데브코스 5기 시작</td></tr>
<tr><td align="center"><b>2025</b></td><td>데브코스 웹툰 데이터 플랫폼 <b>우수 프로젝트</b> (Airflow · Spark · dbt · Redshift) · 강남구 GenAI 과정 급식 가격 예측 PL, <b>우수 프로젝트상(강남구청장)</b> · 더에이아이랩 데이터분석 인턴</td></tr>
<tr><td align="center"><b>2026</b></td><td>KT 청년취업사관학교 (멀티에이전트) · SK AX <b>SKALA 4기</b> — 최종 프로젝트 원큐(AI 발표 코칭) AI 분석 엔진 · SK하이닉스 AI 해커톤 1차 예선 통과 · 원티드 AI 챔피언십</td></tr>
</table>

<br/>

<div align="center">

**Thanks for stopping by.**

</div>
