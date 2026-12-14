import streamlit as st
import os

# Streamlit Cloud Diagnostic Logs
print("=== Streamlit Cloud Diagnostic ===")
print("Current Working Directory (CWD):", os.getcwd())
print("Files in root:", os.listdir("."))
if os.path.exists("physics_sim"):
    print("Files in physics_sim:", os.listdir("physics_sim"))
else:
    print("WARNING: physics_sim folder not found!")
print("==================================")

st.set_page_config(
    page_title="물리학습 지원 포털",
    page_icon="⚛️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# 1. 페이지 정의
home_page = st.Page("home.py", title="🏠 홈 (Home)", default=True)

# 1. 힘의 합성과 운동 예측 섹션 (트리 구조)
vector_decomp_page = st.Page("physics_sim/vector_sim.py", title="📍 [기학] 벡터의 합성과 분해")
position_vector_page = st.Page("physics_sim/position_vector_sim.py", title="📍 [기학] 위치 벡터와 변위")
velocity_page = st.Page("physics_sim/velocity_sim.py", title="🚀 [기학] 평균 속도 탐구")
force_motion_eval_page = st.Page("physics_sim/force_motion_eval.py", title="📝 [과제] 힘의 합성과 운동 예측 문제 풀이")

# 2. 가속도와 포물선 운동 섹션
accel_page = st.Page("physics_sim/projectile_sim.py", title="📘 [기학] 가속도의 정의")
horizontal_page = st.Page("physics_sim/horizontal_projectile.py", title="🏹 [분석1] 수평방향으로 던진 물체의 운동")
compare_page = st.Page("physics_sim/projectile_comparison.py", title="🧪 [보조] 수평 속도 비교")
oblique_page = st.Page("physics_sim/oblique_projectile.py", title="🏹 [분석2] 비스듬히 던진 물체의 운동")
projectile_energy_page = st.Page("physics_sim/projectile_energy_sim.py", title="⚡ [활동6] 포물선 운동의 역학적 에너지 보존")
excel_page = st.Page("physics_sim/projectile_analysis_excel.py", title="📊 [정밀] 데이터 분석")
video_analysis_page = st.Page("physics_sim/video_analysis.py", title="📹 [영상] 분석 보고서 실습")
practice_page = st.Page("physics_sim/projectile_practice.py", title="📝 [과제] 포물선운동 문제풀이")
fortress_game_page = st.Page("physics_sim/projectile_fortress_sim.py", title="🎯 [게임] 물리 포트리스: 포물선 탄도 포격전", url_path="projectile_fortress_sim")
fortress_hd_game_page = st.Page("physics_sim/projectile_fortress_hd_sim.py", title="🎯 [게임-HD] 물리 포트리스 PRO (고화질 엔진)", url_path="projectile_fortress_hd_sim")

# 4. 등속 원운동 섹션
circular_motion_page = st.Page("physics_sim/circular_motion_sim.py", title="🎡 [개념1] 원운동의 기초")
circular_motion_adv_page = st.Page("physics_sim/circular_motion_adv.py", title="🎡 [개념2] 원운동의 표현")
circular_motion_accel_page = st.Page("physics_sim/circular_motion_accel_vec.py", title="🎡 [분석1] 가속도와 벡터")
circular_motion_components_page = st.Page("physics_sim/circular_motion_components.py", title="🎡 [분석2] 원성분과 파동 (업그레이드)")
pendulum_page = st.Page("physics_sim/pendulum_sim.py", title="🕰️ [탐구] 진자의 운동과 힘 분석")
circular_motion_practice_page = st.Page("physics_sim/circular_motion_practice.py", title="📝 [마무리] 원운동 연습 문제")
circular_motion_eval_page = st.Page("physics_sim/circular_motion_eval.py", title="📝 [과제] 원운동 문제 풀이")


# 5. 케플러 법칙 섹션
kepler_history_page = st.Page("physics_sim/kepler_history_sim.py", title="📜 [도입] 행성 운동의 과학사적 변천")
kepler_sim_page = st.Page("physics_sim/kepler_sim.py", title="🪐 [제1법칙] 타원 궤도와 원운동 근사")
kepler_area_page = st.Page("physics_sim/kepler_area_sim.py", title="🪐 [제2법칙] 면적 속도와 역학적 에너지")
kepler_derivation_page = st.Page("physics_sim/kepler_derivation.py", title="🪐 [제3법칙] 조화의 법칙 수학적 유도")
newton_cannon_page = st.Page("physics_sim/newton_cannon_sim.py", title="🚀 [탐구] 뉴턴 대포와 인공위성", url_path="newton_cannon_sim")
kepler_data_page = st.Page("physics_sim/kepler_data.py", title="🪐 [분석] 조화의 법칙 데이터")
kepler_gravity_page = st.Page("physics_sim/gravity_sim.py", title="🔭 [탐구] 중력 물리 계산기")
kepler_practice_page = st.Page("physics_sim/kepler_practice.py", title="📝 [마무리] 케플러 법칙 연습")
kepler_eval_page = st.Page("physics_sim/kepler_eval.py", title="📝 [과제] 케플러 법칙 문제 풀이")
kepler_project_page = st.Page("physics_sim/kepler_project.py", title="🚀 [평가] 화성 탐사 설계")
kepler_report_page  = st.Page("physics_sim/kepler_report.py",  title="📑 [보고서] 연구보고서 작성")

# 5. 일반 상대성 이론 섹션
relativity_sim_page = st.Page("physics_sim/relativity_sim.py", title="🚀 [가속] 가속좌표계와 관성력")
elevator_sim_page = st.Page("physics_sim/elevator_sim.py", title="🛗 [가속] 엘리베이터와 몸무게")
circular_relativity_page = st.Page("physics_sim/circular_motion_relativity.py", title="🎡 [가속] 회전 원판과 원심력")
artificial_gravity_page = st.Page("physics_sim/artificial_gravity_sim.py", title="🌌 [탐구] 우주정거장과 인공중력")
light_path_sim_page = st.Page("physics_sim/equivalence_principle_sim.py", title="🌓 [탐구] 등가 원리와 시공간 곡률")
rocket_time_sim_page = st.Page("physics_sim/rocket_time_dilation_sim.py", title="⏱️ [탐구] 로켓 빛 신호와 중력 시간 지연")
space_exchange_page = st.Page("physics_sim/space_exchange_sim.py", title="💹 [융합] 우주 거래소의 시계 (중력 시간 지연 × 주식 체결)")
einstein_gravity_page = st.Page("physics_sim/einstein_gravity_sim.py", title="🌌 [분석] 아인슈타인의 중력과 시간")
gravitational_lensing_page = st.Page("physics_sim/gravitational_lensing_sim.py", title="🔭 [탐구] 중력 렌즈와 시공간 곡률")
general_relativity_eval_page = st.Page("physics_sim/general_relativity_eval.py", title="📝 [과제] 등가 원리와 시공간의 휨 형성평가 문제 풀이", url_path="general_relativity_eval")

# 6. 탈출속도와 블랙홀 섹션 (신규)
escape_velocity_page = st.Page("physics_sim/escape_velocity_sim.py", title="🚀 [탐구1] 탈출속도 탐구")
satellite_mechanical_energy_page = st.Page("physics_sim/satellite_mechanical_energy_sim.py", title="🛰️ [탐구1-2] 인공위성의 역학적 에너지 보존", url_path="satellite_mechanical_energy_sim")
momentum_cart_page = st.Page("physics_sim/momentum_cart_sim.py", title="🛒 [탐구2] 운동량 보존 법칙 실험")
nuri_rocket_page = st.Page("physics_sim/nuri_rocket_staging_sim.py", title="🚀 [탐구2-2] 누리호 5차 발사 다단·페어링 분리")
black_hole_page = st.Page("physics_sim/black_hole_sim.py", title="🌑 [탐구3] 블랙홀 탐구")

# 7. 수행평가 섹션
video_analysis_eval_page = st.Page("physics_sim/video_analysis_eval.py", title="📹 [수행1] 포물선 운동 영상 분석 보고서")
satellite_orbit_assessment_page = st.Page("physics_sim/satellite_orbit_assessment.py", title="🛰️ [수행자료] 실제 인공위성 궤도 데이터")
satellite_launch_sim_page = st.Page("physics_sim/satellite_launch_sim.py", title="🚀 [수행자료] 위성 발사·궤도 시뮬레이션", url_path="satellite_launch_sim")
submission_list_page = st.Page("physics_sim/submission_list_view.py", title="📋 [제출목록] 1차시 JSON 제출 목록", url_path="submission_list_1")
assessment2_guide_page = st.Page("physics_sim/assessment2_guide_components.py", title="🚗 [수행2 안내] 미래형 모빌리티 음향 탐구 안내자료", url_path="assessment2_guide")
# [수행2] 모둠 실험 보고서 — 평가 당일 True 로 바꾸면 메뉴에 나타남.
# False 여도 주소(/assessment2_report)로는 열 수 있음(교사 미리보기용). 메뉴 링크만 숨김.
ASSESSMENT2_REPORT_OPEN = True
assessment2_report_page = st.Page("physics_sim/assessment2_report.py", title="🧪 [수행2] 모둠 실험 보고서 (정상파 공명 음속)", url_path="assessment2_report")
# [수행2 슬라이드] 2026-12-04(금) 08:00 (한국 시간) 자동 공개. 그 전에는 메뉴에서 숨기고 페이지 내용도 잠금.
# 교사 미리보기: 주소 뒤에 ?preview=1 을 붙이면 공개 전에도 열림.
from datetime import datetime, timedelta, timezone
ASSESSMENT2_SLIDES_OPEN_AT = datetime(2026, 12, 4, 8, 0, tzinfo=timezone(timedelta(hours=9)))
ASSESSMENT2_SLIDES_OPEN = datetime.now(timezone.utc) >= ASSESSMENT2_SLIDES_OPEN_AT
assessment2_slides_page = st.Page("physics_sim/assessment2_doppler_anc_sim.py", title="🔊 [수행2 슬라이드] 도플러 효과 · 능동 소음 제어(ANC)", url_path="assessment2_doppler_anc_slides")
# [수행평가 반영으로 인한 임시 비활성화]
# satellite_orbit_eval_page = st.Page("physics_sim/satellite_orbit_sim.py", title="🛰️ [수행연습] 포물선과 궤도 역학적 연결")
# satellite_nasa_page = st.Page("physics_sim/satellite_orbit_sim_nasa.py", title="🛰️ [분석] NASA 실제 위성 궤도")

# 7. 전기장 섹션 (신규)
gravity_electric_page   = st.Page("physics_sim/gravity_electric_comparison.py", title="⚖️ [도입] 중력장과 전기장 비교")
charges_fields_web_page = st.Page("physics_sim/charges_and_fields_web.py",     title="⚡ [탐구] 전하와 전기장 방향")
electric_field_3d_page  = st.Page("physics_sim/electric_field_3d_sim.py",       title="🔌 [해보기] 전기력선 그리기")
electric_field_page     = st.Page("physics_sim/electric_field_sim.py",          title="🔬 [실험] 전기장 세기 탐구")

# 8. 기타 탐구 섹션 (신규)
nerve_conduction_page = st.Page("physics_sim/nerve_conduction_sim.py", title="⚡ [기타] 신경 흥분 전도와 전달")
relative_velocity_truck_page = st.Page("physics_sim/relative_velocity_truck_sim.py", title="🚚 [기타] 상대속도 3D 스턴트: 80km/h 트럭 인간 발사", url_path="relative_velocity_truck_sim")

# 9. 저항의 연결 섹션 (개념 및 탐구 추가)
current_model_page = st.Page("physics_sim/current_model_sim.py", title="🔌 [개념] 도선 내 전하 흐름 모델")
resistor_formula_page = st.Page("physics_sim/resistor_formula_sim.py", title="🔌 [개념] 저항의 연결과 공식 학습")
resistor_connection_page = st.Page("physics_sim/resistor_connection_sim.py", title="🔌 [탐구] 저항의 연결과 소비 전력")
market_resistor_page = st.Page("physics_sim/market_resistor_sim.py", title="🔌 [융합] 직류 회로와 시장 원리의 구조적 전이 탐구")

# 10. 트랜지스터 섹션 (신규)
transistor_page = st.Page("physics_sim/transistor_sim.py", title="🔌 [탐구] PNP BJT 트랜지스터의 동작 원리와 포화")

# 11. 탄성파와 소리 섹션 (신규)
shm_components_page = st.Page("physics_sim/shm_components.py", title="〰️ [탐구] 단진동: 복원력 · 그림자 사영 · 주기")
shm_eval_page = st.Page("physics_sim/shm_eval.py", title="📝 [과제] 단진동 형성평가 문제 풀이", url_path="shm_eval")
wave_components_page = st.Page("physics_sim/wave_components.py", title="🌊 [탐구] 탄성파: 진행 · 속력 · 반사와 투과")
wave_eval_page = st.Page("physics_sim/wave_eval.py", title="📝 [과제] 탄성파 형성평가 문제 풀이", url_path="wave_eval")
doppler_components_page = st.Page("physics_sim/doppler_components.py", title="🚑 [탐구] 도플러 효과와 속도 측정", url_path="doppler_components")
doppler_eval_page = st.Page("physics_sim/doppler_eval.py", title="📝 [과제] 도플러 효과 형성평가 문제 풀이", url_path="doppler_eval")
interference_components_page = st.Page("physics_sim/interference_components.py", title="🔊 [탐구] 음파의 간섭과 소음 제어", url_path="interference_components")
interference_eval_page = st.Page("physics_sim/interference_eval.py", title="📝 [과제] 음파의 간섭과 소음 제어 형성평가 문제 풀이", url_path="interference_eval")
standing_wave_components_page = st.Page("physics_sim/standing_wave_components.py", title="🎸 [탐구] 정상파와 악기", url_path="standing_wave_components")
standing_wave_eval_page = st.Page("physics_sim/standing_wave_eval.py", title="📝 [과제] 정상파와 악기 형성평가 문제 풀이", url_path="standing_wave_eval")

# 네비게이션 구성
pg = st.navigation({
    "🔎 자기주도 탐구": [st.Page("physics_sim/inquiry.py", title="안내 · 보고서 작성 · 제출", url_path="inquiry")],
    "🏠 메인": [home_page],
    "📑 수행평가 : 역학과 에너지로 증명하는 최적의 위성 임무 궤도 설계 탐구": [
        video_analysis_eval_page,
        satellite_orbit_assessment_page,
        satellite_launch_sim_page,
        submission_list_page,
        assessment2_guide_page,
        assessment2_report_page,
        assessment2_slides_page,
        # satellite_orbit_eval_page,  # 수행평가 진행으로 임시 비활성화
        # satellite_nasa_page         # 수행평가 진행으로 임시 비활성화
    ],
    "📍 학습 주제1: 힘의 합성과 운동 예측": [
        vector_decomp_page, 
        position_vector_page, 
        velocity_page,
        force_motion_eval_page
    ],
    "🏀 학습주제 2: 포물선 운동": [
        accel_page, 
        horizontal_page, 
        compare_page, 
        oblique_page, 
        projectile_energy_page,
        excel_page, 
        video_analysis_page, 
        practice_page,
        fortress_game_page,
        fortress_hd_game_page
    ],
    "🎡 학습주제 3: 등속 원운동": [
        circular_motion_page,
        circular_motion_adv_page,
        circular_motion_accel_page,
        circular_motion_components_page,
        pendulum_page,
        circular_motion_practice_page,
        circular_motion_eval_page
    ],
    "🪐 학습주제 4: 케플러 법칙": [
        kepler_history_page,
        kepler_sim_page,
        kepler_area_page,
        kepler_derivation_page,
        newton_cannon_page,
        kepler_data_page,
        kepler_gravity_page,
        kepler_practice_page,
        kepler_eval_page,
        kepler_project_page,
        kepler_report_page
    ],
    "🚀 학습주제 5: 일반 상대성 이론": [
        relativity_sim_page,
        elevator_sim_page,
        circular_relativity_page,
        artificial_gravity_page,
        light_path_sim_page,
        rocket_time_sim_page,
        space_exchange_page,
        einstein_gravity_page,
        gravitational_lensing_page,
        general_relativity_eval_page
    ],
    "🌑 학습주제 6: 탈출속도와 블랙홀": [
        escape_velocity_page,
        satellite_mechanical_energy_page,
        momentum_cart_page,
        nuri_rocket_page,
        black_hole_page
    ],
    "⚡ 학습주제 7: 전기장": [
        gravity_electric_page,
        charges_fields_web_page,
        electric_field_3d_page,
        electric_field_page
    ],
    "🔌 학습주제 8: 저항의 연결": [
        current_model_page,
        resistor_formula_page,
        resistor_connection_page,
        market_resistor_page
    ],
    "🔌 학습주제 9: 트랜지스터": [
        transistor_page
    ],
    "🔊 학습주제 10: 탄성파와 소리": [
        shm_components_page,
        shm_eval_page,
        wave_components_page,
        wave_eval_page,
        doppler_components_page,
        doppler_eval_page,
        interference_components_page,
        interference_eval_page,
        standing_wave_components_page,
        standing_wave_eval_page
    ],
    "⚡ 기타 탐구 주제": [
        nerve_conduction_page,
        relative_velocity_truck_page
    ]
})

# 사이드바 카드 푸터
st.sidebar.markdown("---")
st.sidebar.markdown("""
    <div style="background-color: #f8fafc; border: 1px solid #e2e8f0; border-radius: 12px; padding: 16px; text-align: center;">
        <div style="font-size: 1.6rem; margin-bottom: 8px;">⚛️</div>
        <div style="font-weight: 700; color: #1e293b; font-size: 0.9rem;">사곡고등학교 물리실</div>
        <div style="color: #64748b; font-size: 0.7rem;">Student Learning Portal v2.0</div>
        <div style="color: #475569; font-size: 0.75rem; font-weight: 600; margin-top: 6px;">만든이 수석교사 최연호</div>
    </div>
""", unsafe_allow_html=True)

# 공통 헤더
st.markdown("""
    <div style="display: flex; align-items: center; gap: 8px; margin-bottom: 15px;">
        <span style="font-size: 1.2rem;">⚛️</span>
        <span style="font-size: 0.9rem; font-weight: 600; color: #64748b;">사곡고등학교 물리실</span>
    </div>
""", unsafe_allow_html=True)

if not ASSESSMENT2_SLIDES_OPEN:
    st.markdown("""<style>
    [data-testid="stSidebarNav"] li:has(a[href$="/assessment2_doppler_anc_slides"]) { display: none !important; }
    </style>""", unsafe_allow_html=True)

if not ASSESSMENT2_REPORT_OPEN:
    st.markdown("""<style>
    [data-testid="stSidebarNav"] li:has(a[href$="/assessment2_report"]) { display: none !important; }
    </style>""", unsafe_allow_html=True)

pg.run()
