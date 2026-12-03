import os
import streamlit as st
import streamlit.components.v1 as components

# 헤더 섹션
st.title("🚚 [기타] 상대속도 3D 스턴트: 80 km/h 트럭 인간 발사")
st.caption(
    "시속 80 km/h로 달리는 트럭에서 반대 방향으로 시속 80 km/h로 발사할 때 일어나는 상대속도 상쇄 현상을 "
    "지면 관점과 트럭 관점 두 가지 좌표계로 동시에 비교하는 3D 실사 시뮬레이션입니다."
)

# 3D HTML 시뮬레이션 로드
html_path = os.path.join(os.path.dirname(__file__), "relative-velocity-truck-sim.html")
if os.path.exists(html_path):
    with open(html_path, "r", encoding="utf-8") as f:
        html_content = f.read()
    components.html(html_content, height=1340, scrolling=True)
else:
    st.error("⚠️ 상대속도 3D 시뮬레이션 HTML 파일(relative-velocity-truck-sim.html)을 찾을 수 없습니다.")

# 하단 물리적 근거 및 실제 유튜브 스턴트 출처 명시
st.markdown("---")
st.info(
    "🎬 **물리적 근거 및 출처 안내 (실제 유튜브 스턴트)**  \n"
    "이 시뮬레이션은 슬로베니아 스턴트 팀 **DD Squad**가 실제 시속 80 km/h로 주행하는 트럭 적재함에서 "
    "반대 방향(뒤쪽)으로 시속 80 km/h의 인간 캐터펄트를 이용해 사출함으로써 지면 기준 수평 속도를 0으로 상쇄한 "
    "실제 유튜브 스턴트 실험(KNN 보도)을 바탕으로 제작되었습니다.  \n"
    "👉 원본 영상 링크: https://youtu.be/XJHkRrEwjSI"
)

with st.expander("📺 실제 유튜브 스턴트 영상 바로 보기 (https://youtu.be/XJHkRrEwjSI)", expanded=False):
    st.video("https://youtu.be/XJHkRrEwjSI")
