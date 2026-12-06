"""README 이미지 생성: python3 assets/src/build.py (Chrome headless 필요)"""
import subprocess, pathlib, html

ROOT = pathlib.Path(__file__).resolve().parents[1]
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"

THEMES = {
    "light": dict(bg="#FFFFFF", page="transparent", fg="#0F172A", sub="#475569", mute="#94A3B8",
                  line="#E2E8F0", chip="#F1F5F9", grid="rgba(15,23,42,.06)"),
    "dark":  dict(bg="#0F141B", page="transparent", fg="#E6EDF3", sub="#9DA7B3", mute="#6E7781",
                  line="#262D36", chip="#161C24", grid="rgba(230,237,243,.06)"),
}

BASE_CSS = """
@font-face{font-family:NK;src:local('Noto Sans KR');}
*{box-sizing:border-box;margin:0;padding:0}
html,body{background:transparent;width:%(w)dpx;height:%(h)dpx;overflow:hidden}
body{font-family:'Noto Sans KR','Apple SD Gothic Neo',sans-serif;color:var(--fg);-webkit-font-smoothing:antialiased}
.mono{font-family:'JetBrains Mono',monospace}
.card{position:absolute;inset:6px;background:var(--bg);border:1px solid var(--line);border-radius:22px;overflow:hidden}
"""

def vars_css(t, accent):
    th = THEMES[t]
    a = accent[t]
    return ":root{" + ";".join([
        f"--bg:{th['bg']}", f"--fg:{th['fg']}", f"--sub:{th['sub']}", f"--mute:{th['mute']}",
        f"--line:{th['line']}", f"--chip:{th['chip']}", f"--grid:{th['grid']}", f"--a:{a}",
    ]) + "}"

def render(name, w, h, body, css, accent):
    for t in THEMES:
        doc = f"""<!DOCTYPE html><html><head><meta charset="utf-8"><style>
{BASE_CSS % dict(w=w, h=h)}{vars_css(t, accent)}{css}</style></head><body>{body}</body></html>"""
        src = ROOT / "src" / f"{name}-{t}.html"
        src.write_text(doc, encoding="utf-8")
        out = ROOT / f"{name}-{t}.png"
        subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars",
                        "--force-device-scale-factor=2", "--default-background-color=00000000",
                        f"--window-size={w},{h}", f"--screenshot={out}", src.as_uri()],
                       check=True, capture_output=True)
        print("wrote", out.name)

# ---------- 배너 ----------
INDIGO = {"light": "#4F46E5", "dark": "#8B85FF"}
banner_css = """
.card{background:
  radial-gradient(circle at 1px 1px,var(--grid) 1px,transparent 0) 0 0/22px 22px,var(--bg)}
.glow{position:absolute;right:-120px;top:-160px;width:560px;height:560px;border-radius:50%;
  background:radial-gradient(closest-side,color-mix(in srgb,var(--a) 22%,transparent),transparent)}
.l{position:absolute;left:56px;top:50px;width:600px}
.id{font-size:14px;color:var(--mute);letter-spacing:.5px}
.id b{color:var(--a);font-weight:700}
h1{font-size:50px;line-height:1.08;font-weight:800;letter-spacing:-1.2px;margin-top:18px}
h1 span{color:var(--a)}
.tag{font-size:19px;color:var(--sub);margin-top:14px;font-weight:500}
.rule{margin-top:26px;display:inline-flex;gap:10px;align-items:center;font-size:15px;color:var(--fg);
  background:var(--chip);border:1px solid var(--line);border-radius:999px;padding:9px 16px 9px 12px;font-weight:600}
.dot{width:8px;height:8px;border-radius:50%;background:var(--a);box-shadow:0 0 0 4px color-mix(in srgb,var(--a) 20%,transparent)}
.r{position:absolute;right:48px;top:42px;width:430px;background:color-mix(in srgb,var(--bg) 85%,transparent);
  border:1px solid var(--line);border-radius:16px;padding:18px 20px 14px;backdrop-filter:blur(4px)}
.rh{display:flex;justify-content:space-between;font-size:12px;color:var(--mute);letter-spacing:.6px;margin-bottom:10px}
.row{display:grid;grid-template-columns:118px 1fr;align-items:center;gap:12px;padding:9px 0;border-top:1px dashed var(--line)}
.row:first-of-type{border-top:0}
.k{font-size:13px;color:var(--sub);font-weight:600;line-height:1.25}
.bars{display:flex;flex-direction:column;gap:5px}
.bar{display:flex;align-items:center;gap:8px;font-size:12.5px}
.bar i{display:block;height:8px;border-radius:4px}
.bar .b{background:var(--line)}
.bar .f{background:var(--a)}
.bar em{font-style:normal;color:var(--mute)}
.bar strong{color:var(--fg)}
"""
def bar_row(label, before, after, bw, aw):
    return f"""<div class="row"><div class="k">{label}</div><div class="bars">
<div class="bar mono"><i class="b" style="width:{bw}px"></i><em>{before}</em></div>
<div class="bar mono"><i class="f" style="width:{aw}px"></i><strong>{after}</strong></div></div></div>"""
banner_body = f"""<div class="card"><div class="glow"></div>
<div class="l"><div class="id mono"><b>EJ04</b> &nbsp;/&nbsp; github.com/5solemi5</div>
<h1>AI Service Engineer<br><span>Data &amp; Backend</span></h1>
<div class="tag">데이터에서 시작해, LLM 에이전트와 AI 서비스를 백엔드까지 만듭니다.</div>
<div class="rule"><span class="dot"></span>나아졌는지 숫자로 확인하기 전에는 넘기지 않습니다</div></div>
<div class="r"><div class="rh mono"><span>MEASURE → FIX → RE-MEASURE</span><span>before / after</span></div>
{bar_row("에이전트 처리 시간", "269.4s", "51.4s", 190, 36)}
{bar_row("LLM 상담 정답", "2/12", "12/12", 32, 190)}
{bar_row("재고 10개 동시 주문", "95건 판매", "10건 판매", 190, 20)}
</div></div>"""
render("banner", 1200, 330, banner_body, banner_css, INDIGO)

# ---------- 프로젝트 카드 ----------
card_css = """
.card::before{content:'';position:absolute;left:0;top:0;right:0;height:4px;background:var(--a)}
.wrap{position:absolute;inset:30px 32px 26px}
.top{display:flex;justify-content:space-between;align-items:center}
.pill{font-size:13px;font-weight:700;color:var(--a);background:color-mix(in srgb,var(--a) 12%,transparent);
  border-radius:999px;padding:5px 12px}
.when{font-size:13px;color:var(--mute)}
h2{font-size:31px;font-weight:800;letter-spacing:-.6px;margin-top:16px}
.desc{font-size:15.5px;color:var(--sub);margin-top:6px;line-height:1.45;height:45px}
.kpis{display:grid;grid-template-columns:repeat(3,1fr);margin-top:20px;border-top:1px solid var(--line)}
.kpi{padding:16px 10px 0 0}
.kpi+.kpi{padding-left:16px;border-left:1px solid var(--line)}
.v{font-size:29px;font-weight:800;letter-spacing:-.8px;color:var(--a);white-space:nowrap}
.v small{font-size:17px;font-weight:700;color:var(--mute);letter-spacing:0}
.lb{font-size:13px;color:var(--sub);margin-top:4px;line-height:1.35}
.stack{position:absolute;left:0;right:0;bottom:0;font-size:12.5px;color:var(--mute);display:flex;justify-content:space-between}
.stack b{color:var(--sub);font-weight:600}
"""
PROJECTS = [
    ("card-oneq", {"light": "#4F46E5", "dark": "#8B85FF"}, "AI · 최종 프로젝트", "2026.10–12 · 5인",
     "원큐 OneQ", "제안 발표 영상을 제안서·RFP와 대조하는 리허설 코치<br>본인: AI 분석 엔진 담당 · 엔진 리뷰어",
     [("0.9%", "STT 글자 오류율<br>(4종 비교 후 선정)"), ("0<small>건</small>", "말하지 않은 내용을<br>'전달'로 본 판정 (90건)"), ("1.82", "AI–사람 점수 오차<br>→ 기준표 개정")],
     "FastAPI · faster-whisper · MediaPipe · Kiwi", "SKT 과제 · 저장소 비공개"),
    ("card-stacklens", {"light": "#0E7490", "dark": "#38BDF8"}, "Data · ML", "2026.09–10 · 개인",
     "StackLens", "HBM 적층 수율을 위한 KGD 선별<br>SK하이닉스 AI 해커톤 1차 예선 통과",
     [("81<small>만 장</small>", "실제 웨이퍼맵<br>Parquet·DuckDB 정제"), ("0.628", "위험 순위 AUC<br>(현업 규칙 0.561)"), ("−5.3%", "16단 양품 스택당<br>비용")],
     "LightGBM · DuckDB · Streamlit · GitHub Actions", "라이브 데모"),
    ("card-agent", {"light": "#C2410C", "dark": "#FB923C"}, "LLM Agent", "2026.10 · 개인",
     "장애 대응 에이전트 개선", "받은 에이전트를 같은 질문 9개로 먼저 재고<br>원인을 찾아 고쳤습니다",
     [("51.4<small>s</small>", "장애 질문 6개 처리<br>(전 269.4s)"), ("3→0", "조사 누락"), ("80", "pytest<br>(전 0건)")],
     "LangGraph · MCP · RAG · LangSmith", "Before/After 실측"),
    ("card-spendlens", {"light": "#047857", "dark": "#34D399"}, "LLM Agent", "2026.10 · 개인",
     "SpendLens", "카드 내역 상담 에이전트 — 금액은 코드가,<br>문장은 LLM이 맡게 나눴습니다",
     [("12/12", "같은 질문 12개 정답<br>(통째 입력 시 2/12)"), ("0<small>건</small>", "지어낸 금액이<br>섞인 답변 (전 6)"), ("−94%", "프롬프트 토큰<br>131,600→7,765")],
     "LangGraph · MCP Tool 11 · FastAPI SSE · Vue", "사람 승인 후 저장"),
    ("card-regradar", {"light": "#6D28D9", "dark": "#A78BFA"}, "LLM · RAG", "2026.09 · 개인",
     "규제 레이더", "법령 변경이 내 업무에 주는 영향만 골라<br>원문 근거와 함께 알려 줍니다",
     [("100%", "화면에 나온<br>인용 정확도"), ("0%", "적용 판정<br>오탐률"), ("0<small>건</small>", "LLM의 법령 사실<br>필드 유출")],
     "Next.js · FastAPI · LangChain · Supabase", "개발셋 15건 기준"),
    ("card-shop", {"light": "#BE123C", "dark": "#FB7185"}, "Backend", "2026.08 · 개인",
     "SKALA SHOP", "동시 주문이 서로를 덮어쓰는 문제를<br>먼저 재현하고 숫자로 막았습니다",
     [("95→10", "재고 10개·동시 100건<br>판매 수 (비관적 락)"), ("9→0", "포인트 충돌로<br>거부된 주문"), ("45", "Testcontainers<br>실DB 테스트")],
     "Spring Boot · JPA · PostgreSQL · React", "PR #1 동시성"),
]
for key, acc, pill, when, title, desc, kpis, stack, note in PROJECTS:
    k = "".join(f'<div class="kpi"><div class="v">{v}</div><div class="lb">{l}</div></div>' for v, l in kpis)
    body = f"""<div class="card"><div class="wrap">
<div class="top"><span class="pill">{pill}</span><span class="when mono">{when}</span></div>
<h2>{title}</h2><div class="desc">{desc}</div><div class="kpis">{k}</div>
<div class="stack mono"><b>{stack}</b><span>{note} →</span></div></div></div>"""
    render(key, 600, 372, body, card_css, acc)

# ---------- Journey ----------
journey_css = """
.wrap{position:absolute;inset:34px 40px}
.hd{font-size:13px;color:var(--mute);letter-spacing:.8px}
.tl{position:relative;display:grid;grid-template-columns:repeat(4,1fr);gap:22px;margin-top:22px}
.tl::before{content:'';position:absolute;left:6px;right:0;top:7px;height:2px;background:var(--line)}
.c{position:relative}
.n{width:16px;height:16px;border-radius:50%;background:var(--bg);border:3px solid var(--mute);position:relative}
.c.now .n{border-color:var(--a);box-shadow:0 0 0 5px color-mix(in srgb,var(--a) 18%,transparent)}
.y{font-size:26px;font-weight:800;margin-top:14px;letter-spacing:-.5px}
.c.now .y{color:var(--a)}
ul{list-style:none;margin-top:8px}
li{font-size:14px;color:var(--sub);line-height:1.45;padding:3px 0}
li b{color:var(--fg);font-weight:700}
"""
YEARS = [
    ("2023", ["AI소프트웨어 전공 시작", "KOELECTRA 리뷰 감성분석", "LoL 승패 예측 딥러닝"]),
    ("2024", ["Java 서버 프로그래밍", "데이터 엔지니어링 데브코스 5기"]),
    ("2025", ["데브코스 <b>우수 프로젝트</b>", "강남구 GenAI 과정 PL · <b>강남구청장상</b>", "더에이아이랩 데이터분석 인턴"]),
    ("2026", ["KT 청년취업사관학교 (멀티에이전트)", "<b>SK AX SKALA 4기</b> · 원큐 AI 분석 엔진", "SK하이닉스 AI 해커톤 <b>1차 예선 통과</b>", "원티드 AI 챔피언십"]),
]
cols = "".join(
    f'<div class="c{" now" if y == "2026" else ""}"><div class="n"></div><div class="y mono">{y}</div><ul>'
    + "".join(f"<li>{i}</li>" for i in items) + "</ul></div>" for y, items in YEARS)
render("journey", 1200, 300, f'<div class="card"><div class="wrap"><div class="hd mono">JOURNEY</div><div class="tl">{cols}</div></div></div>',
       journey_css, INDIGO)
