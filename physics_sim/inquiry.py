# -*- coding: utf-8 -*-
"""
[자기주도 탐구] 역학과 에너지 — 자기주도 탐구 안내 및 보고서 작성
2026학년도 2학기 · 2학년 역학과 에너지 (2-2 · 2-8) · 사곡고등학교
"""
from datetime import datetime, timedelta, timezone
from io import BytesIO
from pathlib import Path
from xml.sax.saxutils import escape as xml_escape
from zipfile import ZipFile
import html
import json
import os
import re

import streamlit as st

# ════════════════════════════════════════════════════════════════════
# 0. 설정값 및 기본 양식
# ════════════════════════════════════════════════════════════════════
ROOT = Path(__file__).resolve().parent
PADLET = "https://padlet.com/sgh/2-2-2-8-s026e0qcb1v1zvlqhfkb"
TITLE = "자기주도 탐구 보고서"
COURSE = "2026학년도 2학기 · 2학년 역학과 에너지"
DEADLINE = "2026년 12월 23일(수)"
FORM = (ROOT / "inquiry.hwpx").read_bytes()
PDF_BYTES = (ROOT / "inquiry.pdf").read_bytes()


def _find_font(filename: str) -> str:
    for base in (ROOT / "fonts", ROOT.parent / "fonts"):
        p = base / filename
        if p.exists():
            return str(p)
    return ""


FONT_REG = _find_font("NanumGothic.ttf")
FONT_BOLD = _find_font("NanumGothicBold.ttf") or FONT_REG
FONT_SYM = _find_font("DejaVuSans.ttf")

# 7개 보고서 항목: (제목, 입력 질문/안내, 작성 예시)
FIELDS = [
    (
        "탐구 주제와 선택 이유",
        "수행평가에서 예상과 달랐거나 궁금했던 장면은 무엇인가요?",
        "• 계기: 수행평가에서 공이 움직이는 영상을 분석하다가, 바닥에 한 번 튕긴 공이 처음 놓은 높이보다 꽤 낮게 올라오는 장면을 보았다.\n"
        "• 궁금증: 역학적 에너지가 보존된다면 원래 높이 가까이 올라와야 할 것 같은데, 왜 높이가 크게 줄었을까? 또 더 높은 곳에서 떨어뜨릴수록 바닥에 세게 부딪히니 에너지를 더 큰 비율로 잃지 않을까 궁금해져 이 주제를 선택했다.",
    ),
    (
        "나의 탐구 질문",
        "어떤 조건에서 무엇을 비교할지 한 문장의 질문으로 써 보세요.",
        "같은 농구공을 체육관 바닥에 0.50 m와 1.00 m 높이에서 가만히 놓았을 때, 처음 높이에 비해 다시 튀어 오른 높이의 비율(남은 에너지 비율)은 더 높은 곳에서 떨어뜨릴수록 작아질까?",
    ),
    (
        "배경 지식과 예상",
        "관련 물리 법칙과 기호의 의미를 설명하고, 탐구 결과를 예상해 보세요.",
        "• 관련 법칙과 기호: 정지 상태에서 공의 중력 위치 에너지는 Ep = mgh이다. 여기서 m은 공의 질량(kg), g는 중력 가속도(9.8 m/s²), h는 바닥에서 공 중심까지의 높이(m)이다.\n"
        "• 비교 원리: 같은 공을 쓰므로 m과 g가 같다. 따라서 처음 에너지 대비 튕긴 뒤 남은 에너지 비율(Ep₂ / Ep₁)은 높이 비율(h₂ / h₁)과 같다.\n"
        "• 나의 예상: 1.00 m에서 놓으면 바닥에 닿는 속력이 더 커져 공이 더 크게 찌그러지고, 소리와 열로 빠져나가는 에너지 비율이 커질 것이다. 그래서 1.00 m일 때의 반발 높이 비율이 0.50 m일 때보다 작을 것으로 예상한다.",
    ),
    (
        "탐구 과정과 풀이",
        "변인, 자료 출처, 측정 방법과 단계별 계산(식 → 대입 → 정리 · 단위 확인)을 적으세요.",
        "[이해를 돕기 위한 가상 측정 예시]\n"
        "• 변인 정리\n"
        "  - 다르게 한 조건(조작 변인): 처음 놓은 높이 h₁ (0.50 m, 1.00 m)\n"
        "  - 같게 한 조건(통제 변인): 같은 농구공, 같은 체육관 바닥, 처음 속도 0 m/s\n"
        "  - 측정한 값(종속 변인): 첫 번째로 가장 높이 튀어 오른 높이 h₂\n"
        "• 측정 방법: 벽에 1 m 자를 붙여 스마트폰으로 촬영하고, 영상에서 공의 중심을 기준으로 최고점 h₂를 읽었다. (가상 값: h₁ = 0.50 m → h₂ = 0.30 m / h₁ = 1.00 m → h₂ = 0.58 m)\n"
        "• 단계별 풀이 (남은 에너지 비율 R 계산)\n"
        "  ① 식 세우기: m과 g가 약분되므로 R = (mgh₂) / (mgh₁) × 100 % = (h₂ / h₁) × 100 %\n"
        "  ② 0.50 m 대입: R₁ = (0.30 m ÷ 0.50 m) × 100 % = 60 %\n"
        "  ③ 1.00 m 대입: R₂ = (0.58 m ÷ 1.00 m) × 100 % = 58 %\n"
        "  ④ 비교: 두 비율의 차이는 60 % − 58 % = 2 %p이다.",
    ),
    (
        "결과와 결론",
        "나의 탐구 질문에 대한 답과 그 근거(수치·비교 결과)를 함께 쓰세요.",
        "• 결과 요약: 처음 높이가 0.50 m일 때 남은 에너지 비율은 60 %, 1.00 m일 때는 58 %로, 1.00 m 쪽이 2 %p 낮았다.\n"
        "• 결론(질문에 대한 답): 수치만 보면 예상대로 높은 곳에서 비율이 조금 작았지만, 차이가 2 %p로 작고 높이마다 한 번씩만 측정했다. 영상에서 공 중심을 읽을 때 ±0.01 m만 어긋나도 비율이 1~2 %p 달라질 수 있으므로, 이번 자료만으로는 ‘낙하 높이가 클수록 에너지 손실 비율이 커진다’고 단정하기 어렵다.",
    ),
    (
        "새로 알게 된 점과 다음 질문",
        "이번 탐구에서 새롭게 알게 된 점과 한계를 짚고, 다음에 바꿀 조건을 제안하세요.",
        "• 새로 알게 된 점: 1.00 m에서 튀어 오른 높이(0.58 m)가 0.50 m일 때(0.30 m)보다 더 높지만, 처음 높이에 대한 비율로 비교하면 오히려 작을 수 있다는 점을 계산으로 확인했다.\n"
        "• 탐구의 한계: 각 높이에서 1번만 측정해 우연한 오차인지 실제 경향인지 구분하기 어려웠고, 비교한 높이도 두 가지뿐이었다.\n"
        "• 다음 질문: 0.50 m, 1.00 m, 1.50 m, 2.00 m 네 높이에서 각각 5번씩 촬영해 평균과 범위가 겹치는지 비교하면 뚜렷한 감소 경향이 나타날까?",
    ),
    (
        "참고 자료",
        "저자·책명·쪽수 또는 기관·자료명·주소와 AI 활용 범위를 남기세요.",
        "• 개념 참고: OpenStax, University Physics Volume 1, §8.1 Potential Energy of a System, "
        "https://openstax.org/books/university-physics-volume-1/pages/8-1-potential-energy-of-a-system (중력 위치 에너지 정의 확인)\n"
        "• 자료 출처: 높이 값(0.30 m, 0.58 m)은 작성 방법을 보여 주기 위한 가상 예시 자료임\n"
        "• AI 활용 범위: 공이 바닥과 충돌할 때 에너지가 열과 소리로 바뀌는 배경 지식을 찾는 데 ChatGPT를 참고했으며, 교과서·OpenStax 원문으로 사실을 확인한 뒤 계산과 결론은 직접 작성함",
    ),
]

KEYS = ["class", "id", "name", "topic"] + [str(i) for i in range(len(FIELDS))]

# ════════════════════════════════════════════════════════════════════
# 1. 불러오기 대기 데이터 반영 (위젯 생성 전에 실행)
# ════════════════════════════════════════════════════════════════════
if "_inq_pending_load" in st.session_state:
    payload = st.session_state.pop("_inq_pending_load")
    for k in KEYS:
        st.session_state["inq_" + k] = payload[k]
    st.session_state["_inq_loaded_msg"] = True

st.session_state.setdefault("inq_class", "2-2")

# ════════════════════════════════════════════════════════════════════
# 2. 디자인 (video_analysis_eval.py와 통일된 네이비·노란 칸 시스템)
# ════════════════════════════════════════════════════════════════════
st.markdown(
    """
<style>
:root { --navy:#1F3B5C; --blue:#2E6DA4; --soft:#EEF4FA; --line:#D5DEE8; --stu:#FFF8DC; --stu-line:#E8C766; }
[data-testid="stAppViewMainContent"], .main { font-size: 15px; }
.hero { background: linear-gradient(135deg,#1F3B5C 0%,#2E6DA4 100%); color:#fff; border-radius:14px;
        padding:20px 24px; margin-bottom:8px; }
.hero .k { font-size:13px; opacity:.88; letter-spacing:.3px; }
.hero h1 { color:#fff !important; font-size:24px !important; margin:4px 0 6px 0 !important; padding:0 !important; }
.hero .m { font-size:13.5px; opacity:.92; }
.sec { display:flex; align-items:center; gap:10px; margin:26px 0 8px 0; padding-bottom:6px;
       border-bottom:2px solid var(--navy); }
.sec .b { background:var(--navy); color:#fff; border-radius:8px; min-width:30px; height:30px; display:flex;
          align-items:center; justify-content:center; font-weight:700; font-size:14px; }
.sec .t { font-size:18.5px; font-weight:700; color:var(--navy); }
.sec .s { font-size:13px; color:#6B7A8C; margin-left:auto; }
.sec .s-ok { font-size:12.5px; font-weight:700; color:#1B5E20; background:#E8F5E9;
             border:1px solid #A5D6A7; border-radius:20px; padding:2px 10px; margin-left:auto; }
.sec .s-todo { font-size:12.5px; font-weight:600; color:#6B7A8C; background:#F4F7FA;
               border:1px solid var(--line); border-radius:20px; padding:2px 10px; margin-left:auto; }
.q { font-weight:600; margin:10px 0 6px 0; line-height:1.55; color:#1F2D3D; }
.tip { font-size:13px; color:#5B6B7D; background:#F4F7FA; border-left:3px solid #9DB3C9;
       padding:7px 11px; border-radius:4px; margin:6px 0 8px 0; line-height:1.55; }
.legend { font-size:13px; color:#5B6B7D; padding-top:8px; }
.legend .sw { display:inline-block; width:14px; height:14px; border-radius:3px; vertical-align:-2px; margin-right:4px; }
.card-t { font-weight:700; color:var(--navy); font-size:16px; margin-bottom:8px; }
.goal li, .steps li { margin-bottom:5px; line-height:1.6; }
.score { width:100%; border-collapse:collapse; font-size:14px; }
.score td, .score th { border:1px solid var(--line); padding:8px 10px; vertical-align:top; line-height:1.6; }
.score th { background:var(--soft); color:var(--navy); text-align:left; font-weight:700; }
.score ul { margin:0; padding-left:18px; }
.score li { margin-bottom:3px; }
.pill { display:inline-block; background:var(--soft); color:var(--navy); border-radius:20px; padding:2px 10px;
        font-size:13px; margin:2px 4px 2px 0; border:1px solid var(--line); }
.ex-box { background:var(--soft); border:1px solid var(--line); border-left:4px solid var(--blue);
          border-radius:8px; padding:11px 13px; height:100%; }
.ex-box .ex-h { font-size:12.5px; font-weight:700; color:var(--navy); margin-bottom:6px; }
.ex-box .ex-b { font-size:13.5px; color:#243447; line-height:1.65; }
/* 학생 작성 칸 (노란 배경) */
[data-testid="stTextArea"] textarea, [data-testid="stTextInput"] input {
    background: var(--stu) !important; border:1px solid var(--stu-line) !important; color:#222 !important; }
button[kind="primary"], a[data-testid="stBaseLinkButton-primary"] { background:#1F3B5C !important; border-color:#1F3B5C !important; color:#fff !important; }
button[kind="primary"]:hover, a[data-testid="stBaseLinkButton-primary"]:hover { background:#2E6DA4 !important; border-color:#2E6DA4 !important; color:#fff !important; }
.auto-label { font-size:12.5px; color:#2E6DA4; font-weight:600; }
@media print {
  @page { margin: 14mm; size: A4; }
  header, [data-testid="stSidebar"], [data-testid="stToolbar"], [data-testid="stExpander"],
  [data-testid="stFileUploader"], [data-testid="stPopover"], button, .tip, .noprint { display:none !important; }
  .stMarkdown { page-break-inside: avoid !important; }
}
</style>
""",
    unsafe_allow_html=True,
)

# Streamlit 버전에 따른 전체 너비 옵션 처리 (1.46 이상: width="stretch")
_VER = tuple(int(x) for x in re.findall(r"\d+", st.__version__)[:2])
FULL = {"width": "stretch"} if _VER >= (1, 46) else {"use_container_width": True}


def sec(num, title, status=None, sub=""):
    if status is True:
        right = "<div class='s-ok'>✓ 작성됨</div>"
    elif status is False:
        right = "<div class='s-todo'>미작성</div>"
    elif sub:
        right = f"<div class='s'>{sub}</div>"
    else:
        right = ""
    st.markdown(
        f"<div class='sec'><div class='b'>{num}</div><div class='t'>{title}</div>{right}</div>",
        unsafe_allow_html=True,
    )


def tip(text):
    st.markdown(f"<div class='tip'>💡 {text}</div>", unsafe_allow_html=True)


def qtext(text):
    st.markdown(f"<div class='q'>{text}</div>", unsafe_allow_html=True)


def ss(k, default=""):
    v = st.session_state.get("inq_" + k, default)
    return default if v is None else v


def format_example_html(text: str) -> str:
    """예시 본문을 HTML 줄바꿈, 소제목 강조, 클릭 가능한 링크로 변환한다."""
    escaped = html.escape(text)
    escaped = re.sub(
        r"(https?://[^\s)]+)",
        r'<a href="\1" target="_blank" style="color:#2E6DA4; word-break:break-all;">\1</a>',
        escaped,
    )
    lines = []
    for line in escaped.split("\n"):
        # "• 항목명:" 형태의 소제목을 굵게 표시해 구조를 한눈에 파악하도록 돕는다.
        line = re.sub(r"^(• [^:]+:)", r"<b>\1</b>", line)
        line = re.sub(r"^(  - [^:]+:)", r"&nbsp;&nbsp;<b>\1</b>", line)
        if line.startswith("  "):
            line = "&nbsp;&nbsp;" + line.lstrip(" ")
        lines.append(line)
    return "<br>".join(lines)


@st.cache_data(show_spinner=False)
def filled(group, sid, name, date_str, topic, answers):
    """기본 HWPX 양식에 학생 입력 내용을 채워 새 HWPX 바이트를 반환한다."""
    from xml.dom.minidom import parseString

    out = BytesIO()
    with ZipFile(BytesIO(FORM)) as src, ZipFile(out, "w") as dst:
        doc = parseString(src.read("Contents/section0.xml"))
        tables = doc.getElementsByTagName("hp:tbl")

        def put(node, text):
            for child in list(node.childNodes):
                node.removeChild(child)
            node.appendChild(doc.createTextNode(re.sub(r"[\x00-\x08\x0b-\x1f]", "", text)))

        def write(table, cell, text):
            tc = tables[table].getElementsByTagName("hp:tc")[cell]
            sub = tc.getElementsByTagName("hp:subList")[0]
            paras = list(sub.getElementsByTagName("hp:p"))
            for p in paras:
                sub.removeChild(p)
            for line in text.split("\n"):
                p = paras[0].cloneNode(True)
                if not p.getElementsByTagName("hp:t"):
                    p.getElementsByTagName("hp:run")[0].appendChild(doc.createElement("hp:t"))
                put(p.getElementsByTagName("hp:t")[0], line)
                sub.appendChild(p)

        for cell, val in zip([1, 3, 5, 7], [group, sid, name, str(date_str)]):
            write(0, cell, val)
        put(doc.getElementsByTagName("hp:p")[1].getElementsByTagName("hp:t")[1], topic)
        write(1, 1, topic)
        write(1, 3, answers[0])
        for i, answer in enumerate(answers[1:], 2):
            write(i, 0, answer)
        for f in src.infolist():
            data = src.read(f)
            if f.filename == "Contents/section0.xml":
                data = doc.toxml(encoding="utf-8")
            if f.filename == "Preview/PrvText.txt":
                data = "\r\n".join([group, sid, name, topic, *answers]).encode()
            dst.writestr(f, data)
    return out.getvalue()


@st.cache_data(show_spinner=False)
def build_pdf(group, sid, name, date_str, topic, answers):
    """학생 입력 내용을 한글 글꼴이 포함된 A4 제출용 PDF 바이트로 생성한다."""
    from reportlab.lib import colors
    from reportlab.lib.pagesizes import A4
    from reportlab.lib.styles import ParagraphStyle
    from reportlab.lib.units import mm
    from reportlab.pdfbase import pdfmetrics
    from reportlab.pdfbase.ttfonts import TTFont
    from reportlab.platypus import Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle

    if not FONT_REG or not os.path.exists(FONT_REG):
        raise FileNotFoundError("한글 글꼴(NanumGothic.ttf)을 찾을 수 없습니다.")

    if "INQ_NG" not in pdfmetrics.getRegisteredFontNames():
        pdfmetrics.registerFont(TTFont("INQ_NG", FONT_REG))
        pdfmetrics.registerFont(TTFont("INQ_NGB", FONT_BOLD if os.path.exists(FONT_BOLD) else FONT_REG))
    has_sym = bool(FONT_SYM and os.path.exists(FONT_SYM))
    if has_sym and "INQ_DJ" not in pdfmetrics.getRegisteredFontNames():
        pdfmetrics.registerFont(TTFont("INQ_DJ", FONT_SYM))

    ng_map = pdfmetrics.getFont("INQ_NG").face.charToGlyph
    dj_map = pdfmetrics.getFont("INQ_DJ").face.charToGlyph if has_sym else {}

    def esc(s):
        out = []
        for ch in re.sub(r"[\x00-\x08\x0b-\x1f]", "", str(s)):
            e = xml_escape(ch)
            if ch == "\n":
                out.append("<br/>")
            elif ord(ch) not in ng_map and ord(ch) in dj_map:
                out.append(f"<font name='INQ_DJ'>{e}</font>")
            else:
                out.append(e)
        return "".join(out)

    NAVY = colors.HexColor("#1F3B5C")
    HEAD = colors.HexColor("#E3ECF6")
    STU = colors.HexColor("#FFF8DC")
    STU_L = colors.HexColor("#E0B84A")
    GRID = colors.HexColor("#B8C4D2")

    def P(size=9.5, bold=False, color="#222222", align=0, lead=None):
        return ParagraphStyle(
            "inq",
            fontName="INQ_NGB" if bold else "INQ_NG",
            fontSize=size,
            leading=lead or size * 1.5,
            textColor=colors.HexColor(color),
            alignment=align,
            wordWrap="CJK",
        )

    W = 178 * mm
    el = [
        Paragraph(esc(f"{COURSE} · 자기주도 탐구"), P(8.5, False, "#5B6B7D", 1)),
        Paragraph(esc(TITLE), P(16, True, "#1F3B5C", 1, 22)),
        Paragraph(esc(f"탐구 주제: {topic}"), P(11, True, "#2E6DA4", 1, 16)),
        Spacer(1, 6),
    ]

    # 상단 기본 정보 표
    meta_rows = [
        [
            Paragraph("수강반", P(8.5, True, "#1F3B5C", 1)),
            Paragraph(esc(group), P(9, False, "#222222", 1)),
            Paragraph("원적 학번", P(8.5, True, "#1F3B5C", 1)),
            Paragraph(esc(sid), P(9, False, "#222222", 1)),
        ],
        [
            Paragraph("이름", P(8.5, True, "#1F3B5C", 1)),
            Paragraph(esc(name), P(9, False, "#222222", 1)),
            Paragraph("작성일", P(8.5, True, "#1F3B5C", 1)),
            Paragraph(esc(date_str), P(9, False, "#222222", 1)),
        ],
    ]
    meta_tbl = Table(meta_rows, colWidths=[28 * mm, 61 * mm, 28 * mm, 61 * mm])
    meta_tbl.setStyle(
        TableStyle(
            [
                ("GRID", (0, 0), (-1, -1), 0.5, GRID),
                ("BACKGROUND", (0, 0), (0, -1), HEAD),
                ("BACKGROUND", (2, 0), (2, -1), HEAD),
                ("BACKGROUND", (1, 0), (1, -1), STU),
                ("BACKGROUND", (3, 0), (3, -1), STU),
                ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
                ("TOPPADDING", (0, 0), (-1, -1), 4),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
            ]
        )
    )
    el += [meta_tbl, Spacer(1, 8)]

    # 1~7번 탐구 항목
    for i, ((label, _, _), ans) in enumerate(zip(FIELDS, answers), 1):
        hdr = Table([[Paragraph(f"{i}. {esc(label)}", P(11, True, "#1F3B5C"))]], colWidths=[W])
        hdr.setStyle(
            TableStyle(
                [
                    ("LINEBELOW", (0, 0), (-1, -1), 1.1, NAVY),
                    ("LEFTPADDING", (0, 0), (-1, -1), 0),
                    ("TOPPADDING", (0, 0), (-1, -1), 6),
                    ("BOTTOMPADDING", (0, 0), (-1, -1), 3),
                ]
            )
        )
        el += [hdr, Spacer(1, 3)]

        # 긴 답변도 페이지 경계에서 자연스럽게 나뉘도록 줄 단위 행으로 구성한다.
        raw_lines = str(ans).strip().split("\n") if str(ans).strip() else ["(미작성)"]
        body_rows = [
            [Paragraph(esc(ln) if ln.strip() else "&nbsp;", P(9.5, False, "#222222" if str(ans).strip() else "#C0392B"))]
            for ln in raw_lines
        ]
        box = Table(body_rows, colWidths=[W])
        box.setStyle(
            TableStyle(
                [
                    ("BACKGROUND", (0, 0), (-1, -1), STU),
                    ("BOX", (0, 0), (-1, -1), 0.8, STU_L),
                    ("LEFTPADDING", (0, 0), (-1, -1), 8),
                    ("RIGHTPADDING", (0, 0), (-1, -1), 8),
                    ("TOPPADDING", (0, 0), (-1, 0), 6),
                    ("BOTTOMPADDING", (0, -1), (-1, -1), 6),
                    ("TOPPADDING", (0, 1), (-1, -1), 1),
                    ("BOTTOMPADDING", (0, 0), (-1, -2), 1),
                ]
            )
        )
        el += [box, Spacer(1, 5)]

    def footer(cv, doc_):
        cv.saveState()
        cv.setFont("INQ_NG", 7.5)
        cv.setFillColor(colors.HexColor("#8A97A6"))
        cv.drawString(16 * mm, 9 * mm, f"사곡고등학교 2학년 역학과 에너지 · 자기주도 탐구 보고서 ({group} {sid} {name})")
        cv.drawRightString(194 * mm, 9 * mm, f"{doc_.page}쪽")
        cv.restoreState()

    bio = BytesIO()
    SimpleDocTemplate(
        bio,
        pagesize=A4,
        leftMargin=16 * mm,
        rightMargin=16 * mm,
        topMargin=14 * mm,
        bottomMargin=16 * mm,
        title=f"{TITLE} - {topic}",
    ).build(el, onFirstPage=footer, onLaterPages=footer)
    return bio.getvalue()


def make_draft_bytes():
    """현재 입력 상태를 기존 초안 JSON 스키마 그대로 직렬화한다."""
    payload = {k: str(st.session_state.get("inq_" + k, "")) for k in KEYS}
    return json.dumps(payload, ensure_ascii=False, indent=2).encode("utf-8")


# ════════════════════════════════════════════════════════════════════
# 3. 화면 — 머리 및 상단 저장/불러오기/양식 바
# ════════════════════════════════════════════════════════════════════
st.markdown(
    f"""
<div class='hero'>
  <div class='k'>{COURSE} · 자기주도 탐구 (대상: 2-2 · 2-8)</div>
  <h1>🔎 {TITLE}</h1>
  <div class='m'>제출 마감: {DEADLINE}까지 · 제출 후 짧은 구술 테스트 진행</div>
</div>""",
    unsafe_allow_html=True,
)

bar1, bar2, bar3, bar4, bar5 = st.columns([3.0, 0.95, 1.15, 1.15, 1.35])
with bar1:
    st.markdown(
        "<div class='legend'>"
        "<span class='sw' style='background:#FFF8DC;border:1px solid #E8C766'></span>"
        "노란 칸 = 학생 작성 &nbsp;&nbsp; "
        "<span class='sw' style='background:#EEF4FA;border:1px solid #D5DEE8'></span>"
        "파란 상자 = 안내 · 예시</div>",
        unsafe_allow_html=True,
    )
with bar2:
    st.download_button(
        "💾 저장",
        make_draft_bytes(),
        file_name="탐구초안.json",
        mime="application/json",
        key="inq_top_save",
        help="지금까지 입력한 내용을 JSON 초안 파일로 내려받습니다.",
        **FULL,
    )
with bar3:
    with st.popover("📂 불러오기", **FULL):
        draft = st.file_uploader("저장한 초안 파일 (.json)", type=["json"], key="inq_load_json")
        if draft is not None and st.button("이 파일로 이어서 작성", key="inq_load_btn", type="primary", **FULL):
            try:
                d = json.loads(draft.getvalue())
                if not all(isinstance(d[k], str) for k in KEYS) or d["class"] not in ("2-2", "2-8"):
                    raise ValueError
                st.session_state["_inq_pending_load"] = d
                st.rerun()
            except (ValueError, TypeError, KeyError):
                st.error("이 화면에서 저장한 초안(.json) 파일을 선택하세요.")
        st.caption("이전에 💾 저장으로 내려받은 파일을 올리면 작성하던 내용이 복원됩니다.")
with bar4:
    with st.popover("📥 빈 양식", **FULL):
        st.caption("한글 프로그램에서 직접 작성하거나 출력해 초안을 잡을 때 사용하세요.")
        st.download_button("📄 한글 양식 받기 (.hwpx)", FORM, TITLE + ".hwpx", key="inq_pop_hwpx", **FULL)
        st.download_button("🖨️ 인쇄용 PDF 받기 (.pdf)", PDF_BYTES, TITLE + ".pdf", key="inq_pop_pdf", **FULL)
with bar5:
    if PADLET:
        st.link_button("🚀 패들렛 제출방 ↗", PADLET, type="primary", **FULL)

tip(
    "<b>💾 저장</b>으로 내려받은 초안 파일(<code>탐구초안.json</code>)은 <b>내 메일로 보내 저장</b>해 두면, "
    "집이나 다른 장소에서도 <b>📂 불러오기</b>로 열어 이어서 작성할 수 있습니다. "
    "(창을 닫거나 새로고침하면 입력한 내용이 사라집니다.)"
)

if st.session_state.pop("_inq_loaded_msg", False):
    st.success("저장한 초안을 불러왔습니다. 이어서 작성하세요.")

# ════════════════════════════════════════════════════════════════════
# 4. 학생 정보 및 탐구 주제 카드
# ════════════════════════════════════════════════════════════════════
with st.container(border=True):
    st.markdown("<div class='card-t'>👤 학생 정보 및 탐구 주제</div>", unsafe_allow_html=True)
    c1, c2, c3 = st.columns([1, 1.2, 1.2])
    group = c1.selectbox("수강반", ["2-2", "2-8"], key="inq_class")
    sid = c2.text_input("원적 학번 (5자리)", key="inq_id", placeholder="예: 20201").strip()
    name = c3.text_input("이름", key="inq_name", placeholder="예: 홍길동").strip()
    if sid and not re.fullmatch(r"2[0-9]{4}", sid):
        st.warning("학번은 2로 시작하는 5자리 원적 학번으로 입력해 주세요. (예: 20201)")
    topic = st.text_input(
        "탐구 주제",
        key="inq_topic",
        placeholder="예시와 다른 나만의 제목을 적어 보세요.",
    ).strip()
    tip("원적 학번 5자리(예: 20201), 이름, 탐구 주제를 정확히 입력해 주세요. 완성 보고서 파일 이름과 패들렛 제목에 자동으로 반영됩니다.")

# ════════════════════════════════════════════════════════════════════
# 5. 탐구 안내 (배움·윤리 · 원칙 · 진행 순서 · 질문 예시 7가지)
# ════════════════════════════════════════════════════════════════════
st.markdown(
    """
<div style="background:#EEF4FA; border:1px solid #C5D8EC; border-left:4px solid #1F3B5C; border-radius:10px; padding:14px 18px; margin:6px 0 12px 0; color:#1F2D3D; line-height:1.68;">
  <div style="font-weight:700; color:#1F3B5C; font-size:15.5px; margin-bottom:6px;">🌱 왜 스스로 탐구할까요? — 자기주도 탐구의 가치와 연구 윤리</div>
  <div style="font-size:14px;">
    • <b>스스로 묻는 힘(중요성):</b> 주어진 풀이를 따라가는 데서 멈추지 않고, 내 눈으로 의아했던 장면에 직접 질문을 던져 검증해 볼 때 진짜 물리적 사고력이 자랍니다.<br>
    • <b>정직한 탐구(윤리성):</b> 원하는 답에 맞추려고 측정값을 고치거나 AI·타인의 설명을 그대로 옮기지 않습니다. 자료 출처와 AI 활용 범위를 투명하게 밝히고, 예상과 다른 결과나 오차·한계도 있는 그대로 기록하는 것이 과학 탐구의 기본입니다.<br>
    • <b>과정 속의 배움(성장):</b> 완벽하고 화려한 결론보다 “왜 이런 결과가 나왔을까?”를 스스로 따져 보고, 내 말로 설명할 수 있게 되는 과정 그 자체가 가장 값진 배움입니다.
  </div>
</div>
""",
    unsafe_allow_html=True,
)

g1, g2 = st.columns([1, 1])
with g1:
    with st.container(border=True):
        st.markdown("<div class='card-t'>🎯 탐구 방향과 작성 원칙</div>", unsafe_allow_html=True)
        st.markdown(
            f"""
<div class='goal'>
<b>무엇을 탐구하나요?</b>
<ul>
  <li>수행평가에서 <b>예상과 달랐던 장면</b>을 하나 떠올려 나만의 질문을 정합니다.</li>
  <li>실험·시뮬레이션·계산·자료 비교로 답을 찾되, <b>가능하면 직접 측정한 값</b>을 활용하세요.</li>
</ul>
<b>작성할 때 꼭 지킬 점</b>
<ul>
  <li><b>AI와 출처:</b> 배경 지식 조사에는 AI를 활용해도 좋지만 원자료를 확인해 출처를 밝히고, <b>풀이와 결론은 자신의 말로</b> 작성하세요.</li>
  <li><b>계산과 단위:</b> 식을 세운 이유 → 값 대입 → 정리 순서로 단계별로 쓰고, 기호·단위·최종 답의 단위를 확인하세요.</li>
  <li><b>짧은 구술 테스트:</b> 제출 후 왜 그 방법을 택했는지, 결과가 무엇을 뜻하는지 들려주세요.</li>
</ul>
<span class='pill'>대상 2-2 · 2-8</span>
<span class='pill'>마감 {DEADLINE}</span>
<span class='pill'>제출 후 짧은 구술</span>
</div>""",
            unsafe_allow_html=True,
        )

with g2:
    with st.container(border=True):
        st.markdown("<div class='card-t'>🧪 진행 순서 및 양식 안내</div>", unsafe_allow_html=True)
        st.markdown(
            """
<div class='steps'>
<ol>
  <li><b>질문 정하기</b> — 아래 일곱 가지 예시를 참고하거나, 수업에서 생긴 나만의 궁금증 한 가지를 고릅니다.</li>
  <li><b>작성 방식 선택</b> — 이 화면의 <b>1~7번 노란 칸</b>에 바로 쓰거나, 아래 빈 양식을 받아 한글에서 직접 작성합니다.</li>
  <li><b>중간 저장</b> — 작업 중에는 위의 <b>💾 저장</b> 버튼으로 초안(.json)을 수시로 보관하세요. 메일로 보내 저장해 두면 다른 장소에서도 이어서 작성할 수 있습니다.</li>
  <li><b>완성 보고서 받기</b> — 학번·이름·주제와 1~7번을 모두 채우면 맨 아래에서 완성된 <b>한글 보고서(.hwpx)</b>를 받을 수 있습니다.</li>
  <li><b>패들렛 제출 · 구술</b> — 정해진 제목 형식으로 패들렛에 파일을 첨부해 제출한 뒤 짧은 구술 테스트를 진행합니다.</li>
</ol>
</div>""",
            unsafe_allow_html=True,
        )
        b1, b2 = st.columns(2)
        b1.download_button("📄 한글 양식 받기 (.hwpx)", FORM, TITLE + ".hwpx", key="inq_card_hwpx", **FULL)
        b2.download_button("🖨️ 인쇄용 PDF 받기 (.pdf)", PDF_BYTES, TITLE + ".pdf", key="inq_card_pdf", **FULL)

with st.container(border=True):
    st.markdown("<div class='card-t'>📋 질문을 떠올리는 데 도움이 되는 일곱 가지 예시</div>", unsafe_allow_html=True)
    st.markdown(
        "<div style='font-size:13.5px; color:#5B6B7D; margin-bottom:8px;'>"
        "<b>이 목록에서 고를 필요는 없어요.</b> 수업과 수행평가에서 생긴 나만의 궁금증 한 가지를 탐구하세요.</div>",
        unsafe_allow_html=True,
    )
    st.markdown(
        """
<table class='score'>
  <tr>
    <th style='width:24%'>🛰️ 수행 1 · 운동과 위성 궤도</th>
    <td>
      <ul>
        <li>지구에서 화성으로 갈 때는 어느 지점에서 속도를 얼마나 바꿔야 할까?</li>
        <li>고도 400 km의 10 g 파편과 운동장에서 던진 공의 운동 에너지는 얼마나 다를까?</li>
        <li>블랙홀 주변에서 빛이 원을 그리며 움직일 수 있는 반지름은 무엇에 따라 달라질까?</li>
      </ul>
    </td>
  </tr>
  <tr>
    <th>🔊 수행 2 · 소리와 파동</th>
    <td>
      <ul>
        <li>초음속 비행기의 속도가 달라지면 소닉 붐을 만드는 파면의 모양은 어떻게 달라질까?</li>
        <li>자동차 안에서 좌석마다 소음 제어 효과가 다른 이유는 무엇일까?</li>
        <li>전기차 가상 엔진음에 두 소리를 섞으면 맥동의 빠르기는 무엇으로 결정될까?</li>
        <li>혈류를 측정하는 초음파와 한 점에 모으는 치료용 초음파는 파동을 어떻게 다르게 이용할까?</li>
      </ul>
    </td>
  </tr>
</table>""",
        unsafe_allow_html=True,
    )

# ════════════════════════════════════════════════════════════════════
# 6. [1~7] 보고서 작성 본문
# ════════════════════════════════════════════════════════════════════
opt1, opt2 = st.columns([3.2, 1.3])
with opt1:
    st.markdown(
        "<div class='auto-label' style='padding-top:8px;'>"
        "▣ 작성 예시 기준: ‘공을 떨어뜨린 높이와 반발 에너지의 관계’ (예시 속 숫자는 설명용 가상 값입니다.)</div>",
        unsafe_allow_html=True,
    )
with opt2:
    show_examples = st.toggle("👀 작성 예시 나란히 보기", value=True, key="inq_show_examples")

answers = []
for i, (label, hint, example) in enumerate(FIELDS):
    prev_val = str(st.session_state.get(f"inq_{i}", "")).strip()
    sec(i + 1, label, status=bool(prev_val))
    qtext(hint)

    area_height = 290 if i == 3 else (120 if i == 1 else 165)
    if show_examples:
        col_in, col_ex = st.columns([1.55, 1.05], gap="medium")
        with col_in:
            val = st.text_area(
                f"{i + 1}. {label}",
                placeholder=hint,
                height=area_height,
                key=f"inq_{i}",
                label_visibility="collapsed",
            ).strip()
        with col_ex:
            st.markdown(
                f"""
                <div class='ex-box'>
                  <div class='ex-h'>📌 {i + 1}번 작성 예시</div>
                  <div class='ex-b'>{format_example_html(example)}</div>
                </div>""",
                unsafe_allow_html=True,
            )
    else:
        val = st.text_area(
            f"{i + 1}. {label}",
            placeholder=hint,
            height=area_height,
            key=f"inq_{i}",
            label_visibility="collapsed",
        ).strip()
        with st.expander(f"📌 {i + 1}. {label} 작성 예시 보기"):
            st.markdown(
                f"<div class='ex-box'><div class='ex-b'>{format_example_html(example)}</div></div>",
                unsafe_allow_html=True,
            )
    answers.append(val)

# ════════════════════════════════════════════════════════════════════
# 7. [✓] 제출 전 점검 · 완성 보고서 받기 · 패들렛 제출
# ════════════════════════════════════════════════════════════════════
sid_valid = bool(re.fullmatch(r"2[0-9]{4}", sid))
checks = [
    ("원적 학번 (5자리)", sid_valid),
    ("이름", bool(name)),
    ("탐구 주제", bool(topic)),
] + [(f"{i + 1}. {FIELDS[i][0]}", bool(answers[i])) for i in range(len(FIELDS))]

done = sum(ok for _, ok in checks)
all_ready = done == len(checks)

sec("✓", "제출 전 점검 · 보고서 받기 · 패들렛 제출")
st.progress(done / len(checks), text=f"작성 완료 {done} / {len(checks)}")
ck = st.columns(5)
for idx, (cname, ok) in enumerate(checks):
    ck[idx % 5].markdown(("✅ " if ok else "⬜ ") + cname)

with st.container(border=True):
    st.markdown("<div class='card-t'>📥 완성 보고서 파일 생성 (HWPX · PDF) 및 제출</div>", unsafe_allow_html=True)

    if all_ready:
        kst_date = str(datetime.now(timezone(timedelta(hours=9))).date())
        ans_tuple = tuple(answers)
        base_name = f"{group}_{sid}_{name}_탐구보고서"
        hwpx_bytes = filled(group, sid, name, kst_date, topic, ans_tuple)
        try:
            pdf_out = build_pdf(group, sid, name, kst_date, topic, ans_tuple)
            pdf_err = None
        except Exception as e:
            pdf_out = None
            pdf_err = str(e)

        st.success("모든 항목이 채워졌습니다! 아래에서 완성된 **한글(.hwpx)**과 **PDF(.pdf)** 보고서를 내려받으세요.")
        d1, d2, d3 = st.columns([1.35, 1.35, 1.0])
        d1.download_button(
            "⬇️ 완성 보고서 받기 · HWPX",
            hwpx_bytes,
            file_name=f"{base_name}.hwpx",
            type="primary",
            key="inq_dl_final_hwpx",
            **FULL,
        )
        if pdf_out:
            d2.download_button(
                "⬇️ 완성 보고서 받기 · PDF",
                pdf_out,
                file_name=f"{base_name}.pdf",
                mime="application/pdf",
                type="primary",
                key="inq_dl_final_pdf",
                **FULL,
            )
        else:
            d2.warning(f"PDF 생성 실패: {pdf_err}")
        d3.download_button(
            "💾 중간 초안 저장 (JSON)",
            make_draft_bytes(),
            file_name="탐구초안.json",
            mime="application/json",
            key="inq_bottom_save",
            **FULL,
        )
    else:
        missing = [cname for cname, ok in checks if not ok]
        d1, d2 = st.columns([1.8, 1.0])
        d1.warning(
            "완성 보고서(.hwpx · .pdf)를 생성하려면 빠진 항목을 먼저 채워 주세요: **" + ", ".join(missing) + "**"
        )
        d2.download_button(
            "💾 중간 초안 저장 (JSON)",
            make_draft_bytes(),
            file_name="탐구초안.json",
            mime="application/json",
            key="inq_bottom_save",
            **FULL,
        )

    st.markdown(
        """
**제출 방법 (패들렛)**
1. 위 버튼으로 **완성된 보고서(.hwpx 또는 .pdf)**를 내려받습니다. (빈 양식을 받아 한글에서 직접 쓴 경우 그 파일을 준비하세요.)
2. 패들렛 게시물 제목은 아래 순서대로 입력합니다: **`수강반 | 원적 학번 5자리 | 이름 | 탐구 주제`**
3. 완성한 보고서 파일을 첨부하여 패들렛 제출까지 마쳐 주세요.
"""
    )

    if all_ready:
        st.code(f"{group} | {sid} | {name} | {topic}", language=None)
        st.caption("오른쪽 위 복사 버튼을 누르면 패들렛 제목을 바로 복사할 수 있습니다.")
    else:
        st.code("2-2 | 20201 | 홍길동 | 나의 탐구 주제", language=None)
        st.caption("모든 항목을 채우면 내 정보로 완성된 패들렛 제목이 여기에 자동으로 만들어집니다.")

    if PADLET:
        st.markdown(
            f"""<a href="{PADLET}" target="_blank" style="text-decoration:none;">
<div style="background:#1F3B5C;color:#fff;border-radius:10px;padding:14px;text-align:center;font-weight:700;font-size:16px;box-shadow:0 2px 6px rgba(0,0,0,0.15);margin:10px 0 12px;">
🚀 [자기주도 탐구 제출방 (패들렛)] 새 창에서 열기 ↗
<div style="font-size:12px;font-weight:normal;color:#B8C9E0;margin-top:4px;">2-2 · 2-8 자기주도 탐구 제출방 · 완성 보고서(.hwpx 또는 .pdf) 첨부</div>
</div></a>""",
            unsafe_allow_html=True,
        )
    else:
        st.warning("제출 링크 준비 중입니다. 내려받은 보고서 파일(.hwpx)을 잘 보관해 주세요.")

    tip(
        "제출 후에도 <b>💾 저장 파일(JSON)</b>과 <b>완성 보고서(.hwpx)</b>는 지우지 마세요. "
        "짧은 구술 테스트에서 <b>왜 이 방법을 택했는지</b>, <b>결과가 무엇을 뜻하는지</b> 설명할 때 참고할 수 있습니다."
    )

st.caption("사곡고등학교 역학과 에너지 · 시뮬레이션 및 실습 지원 포털")
