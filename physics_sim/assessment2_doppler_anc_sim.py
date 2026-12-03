import streamlit as st
import streamlit.components.v1 as components
import os
from datetime import datetime, timedelta, timezone

# 2026-12-04(금) 08:00 (한국 시간) 공개. 공개 전에는 ?preview=1 로만 열 수 있음(교사 미리보기).
OPEN_AT = datetime(2026, 12, 4, 8, 0, tzinfo=timezone(timedelta(hours=9)))
if datetime.now(timezone.utc) < OPEN_AT and st.query_params.get("preview") != "1":
    st.title("🔊 [수행2 슬라이드] 도플러 효과와 능동 소음 제어(ANC)")
    st.info("🔒 이 자료는 12월 4일(금) 오전 8시에 공개됩니다.")
    st.stop()

st.title("🔊 [수행2 슬라이드] 도플러 효과와 능동 소음 제어(ANC)")
st.caption("수행평가 2 개별 서술형(탄성파와 소리) 연계 인터랙티브 시뮬레이션 슬라이드 (정답·풀이 비공개, 키보드 ←/→ 또는 하단 버튼 이동)")

html_path = os.path.join(os.path.dirname(__file__), "assessment2_doppler_anc_slides.html")
if os.path.exists(html_path):
    with open(html_path, "r", encoding="utf-8") as f:
        html_content = f.read()

    col_info, col_dl = st.columns([4, 1.4])
    with col_info:
        st.info("💡 전체화면이나 오프라인 환경에서 사용하려면 오른쪽 버튼으로 HTML 파일을 다운로드해 브라우저에서 바로 여세요.")
    with col_dl:
        st.download_button(
            label="⬇️ 슬라이드 HTML 다운로드",
            data=html_content.encode("utf-8"),
            file_name="수행평가2_도플러_ANC_반응형슬라이드.html",
            mime="text/html",
            use_container_width=True,
        )

    components.html(html_content, height=840, scrolling=False)
else:
    st.error("⚠️ 수행평가 2 슬라이드 HTML 파일(assessment2_doppler_anc_slides.html)을 찾을 수 없습니다.")
