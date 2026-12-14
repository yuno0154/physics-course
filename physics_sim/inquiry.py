from pathlib import Path
from io import BytesIO
from zipfile import ZipFile

from datetime import datetime, timezone, timedelta
import json
import re
import streamlit as st

ROOT = Path(__file__).resolve().parent
PADLET = ""
TITLE = "자기주도 탐구 보고서"
FORM = (ROOT / "inquiry.hwpx").read_bytes()
FIELDS = [
    ("탐구 주제와 선택 이유", "수행평가에서 궁금했던 장면은 무엇인가요?", "공의 궤적을 분석하다가 첫 번째로 튀어 오른 높이가 처음 높이보다 낮은 이유가 궁금했다."),
    ("나의 탐구 질문", "어떤 조건에서 무엇을 비교할까요?", "같은 공을 같은 바닥에 0.50 m와 1.00 m 높이에서 놓으면 처음 높이에 대한 반발 높이의 비율이 달라질까?"),
    ("배경 지식과 예상", "법칙과 기호의 의미를 설명하고 결과를 예상하세요.", "중력 위치 에너지는 mgh이다. 질량 m과 중력 가속도 g가 같으므로 높이의 비로 에너지 비를 비교할 수 있다. 충돌 때 잃는 에너지의 비율이 같다면 높이의 비도 같을 것이다."),
    ("탐구 과정과 풀이", "변인, 자료 출처, 측정 방법과 단계별 계산을 적으세요.", "예시용 가상 자료이다. 같은 공과 바닥을 쓰고, 충돌 시 공 중심을 높이의 기준으로 삼았다. 영상에서 첫 반발 높이가 각각 0.30 m와 0.58 m라고 가정했다.\n① R = (mgh₂)/(mgh₁) × 100 % = (h₂/h₁) × 100 %\n② (0.30 m ÷ 0.50 m) × 100 % = 60 %\n③ (0.58 m ÷ 1.00 m) × 100 % = 58 %\n④ 60 % − 58 %의 차이는 2 %p이다."),
    ("결과와 결론", "질문에 대한 답과 그 근거를 함께 쓰세요.", "두 비율은 60 %와 58 %로 비슷했다. 각 높이에서 한 번씩만 비교했으므로 2 %p의 차이가 낙하 높이 때문이라고 단정하기 어렵다."),
    ("새로 알게 된 점과 다음 질문", "한계를 짚고 다음에 바꿀 조건을 제안하세요.", "반발 높이가 더 높아도 에너지 비율은 작을 수 있었다. 다음에는 높이별로 다섯 번씩 촬영해 비율의 범위가 겹치는지 확인하고 싶다."),
    ("참고 자료", "저자·책명·쪽수 또는 기관·자료명·주소와 AI 활용 범위를 남기세요.", "OpenStax, University Physics Volume 1, §8.1 Potential Energy of a System, https://openstax.org/books/university-physics-volume-1/pages/8-1-potential-energy-of-a-system (위치 에너지 개념). 높이 값은 설명용 가상 자료이다.")
]


def filled(group, sid, name, date, topic, answers):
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

        for cell, val in zip([1,3,5,7],[group,sid,name,str(date)]):
            write(0,cell,val)
        put(doc.getElementsByTagName("hp:p")[1].getElementsByTagName("hp:t")[1], topic)
        write(1,1,topic)
        write(1,3,answers[0])
        for i,answer in enumerate(answers[1:],2):
            write(i,0,answer)
        for f in src.infolist():
            data = src.read(f)
            if f.filename == "Contents/section0.xml":
                data = doc.toxml(encoding="utf-8")
            if f.filename == "Preview/PrvText.txt":
                data = "\r\n".join([group,sid,name,topic,*answers]).encode()
            dst.writestr(f,data)
    return out.getvalue()


st.title("자기주도 탐구")
st.info("**2-2 · 2-8　|　2026년 12월 23일(수)까지 제출**　·　이후 짧은 구술 테스트")
st.markdown("""수행평가에서 **예상과 달랐던 장면**을 하나 떠올려 보세요. 무엇이 궁금했나요?
그 질문에 실험이나 시뮬레이션, 계산, 자료 비교로 답해 봅시다. 가능하면 직접 측정한 값을 활용하세요.

배경 지식 조사에는 AI를 활용해도 좋아요. 원자료를 확인하고 출처를 밝혀 주세요.
AI나 다른 사람의 설명을 옮겨 쓰지 않고 **풀이와 결론은 자신의 말로** 작성해 주세요.
계산은 식을 세운 이유부터 대입과 정리까지 단계별로 쓰고, 기호와 단위, 최종 답의 단위도 확인하세요.
구술 테스트에서는 왜 그 방법을 택했는지, 결과가 무엇을 뜻하는지 들려주세요.""")
with st.expander("질문을 떠올리는 데 도움이 되는 일곱 가지 예시"):
    st.markdown("""**이 목록에서 고를 필요는 없어요.** 수업에서 생긴 나만의 궁금증 한 가지를 탐구하세요.

**수행1 · 운동과 위성 궤도**
- 지구에서 화성으로 갈 때는 어느 지점에서 속도를 얼마나 바꿔야 할까?
- 고도 400 km의 10 g 파편과 운동장에서 던진 공의 운동 에너지는 얼마나 다를까?
- 블랙홀 주변에서 빛이 원을 그리며 움직일 수 있는 반지름은 무엇에 따라 달라질까?

**수행2 · 소리와 파동**
- 초음속 비행기의 속도가 달라지면 소닉 붐을 만드는 파면의 모양은 어떻게 달라질까?
- 자동차 안에서 좌석마다 소음 제어 효과가 다른 이유는 무엇일까?
- 전기차 가상 엔진음에 두 소리를 섞으면 맥동의 빠르기는 무엇으로 결정될까?
- 혈류를 측정하는 초음파와 한 점에 모으는 치료용 초음파는 파동을 어떻게 다르게 이용할까?""")
a,b=st.columns(2)
a.download_button("한글 양식 받기", FORM, TITLE+".hwpx")
b.download_button("인쇄용 PDF 받기", (ROOT/"inquiry.pdf").read_bytes(),TITLE+".pdf")
st.header("보고서 작성")
st.caption("한글 파일에 직접 쓰거나 아래에서 작성하세요. 페이지를 떠나기 전에 초안을 저장하세요.")
draft=st.file_uploader("저장한 초안 이어 쓰기",type="json")
keys=["class","id","name","topic"]+[str(i) for i in range(7)]
if draft and st.button("초안 불러오기"):
    try:
        d=json.loads(draft.getvalue())
        if not all(isinstance(d[k],str) for k in keys) or d["class"] not in ("2-2","2-8"):
            raise ValueError
        for k in keys:
            st.session_state["inq_"+k]=d[k]
    except (ValueError,TypeError,KeyError):
        st.error("이 화면에서 저장한 초안 파일을 선택하세요.")
a,b,c=st.columns(3)
group=a.selectbox("수강반",["2-2","2-8"],key="inq_class")
sid=b.text_input("학번",key="inq_id").strip()
name=c.text_input("이름",key="inq_name").strip()
topic=st.text_input("탐구 주제",key="inq_topic",placeholder="예시와 다른 나만의 제목을 적어 보세요.").strip()
st.caption("항목별 작성 예시는 ‘공을 떨어뜨린 높이와 반발 에너지의 관계’로 구성했습니다. 숫자는 설명을 위한 가상 값입니다.")
answers=[]
for i,(label,hint,example) in enumerate(FIELDS):
    with st.expander(f"{i+1}. {label} 작성 예시"):
        st.text(example)
    answers.append(st.text_area(f"{i+1}. {label}",placeholder=hint,height=220 if i==3 else 115,key=f"inq_{i}").strip())
st.download_button("초안 저장 · JSON",json.dumps({k:st.session_state["inq_"+k] for k in keys},ensure_ascii=False).encode(),"탐구초안.json")
st.header("패들렛 제출")
if re.fullmatch("2[0-9]{4}",sid) and all([name,topic,*answers]):
    date=datetime.now(timezone(timedelta(hours=9))).date()
    report=filled(group,sid,name,date,topic,answers)
    st.download_button("작성한 보고서 받기 · HWPX",report,f"{group}_{sid}_탐구보고서.hwpx",type="primary")
    st.code(f"{group} | {sid} | {name} | {topic}",language=None)
else:
    st.caption("웹에서 작성한 경우 다섯 자리 원적 학번과 이름, 주제, 일곱 항목을 모두 채우면 완성 파일을 받을 수 있어요.")
st.write("패들렛 제목에 수강반 | 원적 학번 5자리 | 이름 | 탐구 주제 순서로 입력하고 완성한 보고서를 첨부하세요. 파일을 내려받은 뒤 패들렛에서 제출까지 마쳐 주세요.")
if PADLET:
    st.link_button("패들렛에 보고서 제출하기",PADLET,type="primary")
else:
    st.warning("제출 링크 준비 중입니다. 작성한 파일을 보관해 주세요.")

