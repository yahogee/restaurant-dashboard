"""
덕화중 인근 식당 검색 대시보드
실행 방법: streamlit run restaurant_dashboard.py
"""

import streamlit as st
import pandas as pd

# ─────────────────────────────────────────────
# 1. 기본 페이지 설정
# ─────────────────────────────────────────────
st.set_page_config(
    page_title="덕화중 인근 식당 검색",
    page_icon="🍽️",
    layout="wide",
)

# ─────────────────────────────────────────────
# 2. 식당 데이터 정의 (CSV 파일 없이 단독 실행 가능)
# ─────────────────────────────────────────────
@st.cache_data  # 데이터는 한 번만 로드하고 캐싱
def load_data():
    data = {
        "식당이름": [
            "미성복어불고기 들안길점", "바르미스시뷔페 두산점", "푸나왈라", "망향비빔국수 대구수성점",
            "동봉숯불구이 범어점", "서민갈비", "수성못 미즈컨테이너", "아리조나막창",
            "조조칼국수 범어점", "뜨삽 수성못점", "범어만두", "커피명가 수성못점",
            "슬로우라이프", "숨쉬는순두부 수성점", "영생덕", "제주돈돗",
            "신천궁전떡볶이", "우각정본점", "삼수장어", "피자팜비어 본점",
            "왓더버거 대구범어점", "풍기삼계탕", "명성옥", "바우만 스테이크하우스",
            "태우네분식", "상해관", "하동섬진강재첩국", "이게볶음밥 범어본점",
            "어부의바다 시월", "나리노스시",
        ],
        "음식종류": [
            "한식", "일식", "아시안", "한식", "육류", "육류", "양식", "육류",
            "한식", "양식", "분식", "디저트카페", "디저트카페", "한식", "중식", "육류",
            "분식", "한식", "일식", "양식", "양식", "한식", "한식", "양식",
            "분식", "중식", "한식", "한식", "일식", "일식",
        ],
        "주소": [
            "대구 수성구 들안로 87", "대구 수성구 무학로 95", "대구 수성구 수성못길 24",
            "대구 수성구 들안로 52", "대구 수성구 청솔로 126", "대구 수성구 들안로 8",
            "대구 수성구 수성못길 22", "대구 수성구 용학로 115", "대구 수성구 국채보상로 912",
            "대구 수성구 용학로 106-7", "대구 수성구 동대구로 336", "대구 수성구 용학로 116",
            "대구 수성구 동대구로77길 11", "대구 수성구 들안로 44", "대구 수성구 달구벌대로 2132",
            "대구 수성구 범어천로 48", "대구 수성구 국채보상로162길 72", "대구 수성구 신천동로 204",
            "대구 수성구 무학로 123", "대구 수성구 범어천로 126", "대구 수성구 달구벌대로480길 9",
            "대구 수성구 들안로 56", "대구 수성구 동대구로 123", "대구 수성구 동대구로 200",
            "대구 수성구 황금동 456", "대구 수성구 두산동 789", "대구 수성구 상동 123",
            "대구 수성구 범어동 222", "대구 수성구 지산동 333", "대구 수성구 황금동 111",
        ],
        "리뷰점수": [
            4.5, 4.2, 4.8, 4.3, 4.6, 4.7, 4.4, 4.5, 4.8, 4.3, 4.5, 4.2,
            4.6, 4.1, 4.4, 4.7, 4.3, 4.2, 4.6, 4.5, 4.4, 4.0, 4.5, 4.7,
            3.9, 3.8, 4.3, 4.0, 4.6, 4.9,
        ],
        "덕화중과의_거리(km)": [
            1.2, 1.8, 1.9, 1.5, 1.1, 1.6, 1.9, 2.2, 1.4, 2.1, 1.3, 2.2,
            0.8, 1.6, 2.9, 0.9, 1.7, 1.4, 1.7, 0.7, 1.2, 1.5, 1.0, 1.5,
            0.4, 1.7, 2.0, 1.1, 2.5, 0.5,
        ],
    }
    return pd.DataFrame(data)

df = load_data()

# ─────────────────────────────────────────────
# 3. 페이지 제목
# ─────────────────────────────────────────────
st.title("🍽️ 덕화중 인근 식당 검색 대시보드")
st.caption("대구 수성구 덕화중학교 인근 식당 정보를 필터링하고 정렬할 수 있습니다.")
st.divider()

# ─────────────────────────────────────────────
# 4. 사이드바 – 필터링 컨트롤
# ─────────────────────────────────────────────
with st.sidebar:
    st.header("🔍 필터 설정")

    # 4-1. 음식 종류 멀티 셀렉트
    all_categories = sorted(df["음식종류"].unique().tolist())  # 중복 없이 정렬
    selected_categories = st.multiselect(
        "음식 종류 선택",
        options=all_categories,
        default=all_categories,  # 기본값: 전체 선택
        help="원하는 음식 종류를 하나 이상 선택하세요.",
    )

    st.markdown("---")

    # 4-2. 리뷰 점수 슬라이더
    min_score = float(df["리뷰점수"].min())
    max_score = float(df["리뷰점수"].max())
    score_threshold = st.slider(
        "최소 리뷰 점수",
        min_value=min_score,
        max_value=max_score,
        value=min_score,        # 기본값: 최저 점수 (전체 표시)
        step=0.1,
        format="%.1f점",
        help="선택한 점수 이상인 식당만 표시됩니다.",
    )

    st.markdown("---")

    # 4-3. 거리 슬라이더
    min_dist = float(df["덕화중과의_거리(km)"].min())
    max_dist = float(df["덕화중과의_거리(km)"].max())
    dist_threshold = st.slider(
        "최대 거리 (km)",
        min_value=min_dist,
        max_value=max_dist,
        value=max_dist,         # 기본값: 최대 거리 (전체 표시)
        step=0.1,
        format="%.1fkm",
        help="선택한 거리 이내의 식당만 표시됩니다.",
    )

# ─────────────────────────────────────────────
# 5. 데이터 필터링 적용
# ─────────────────────────────────────────────
filtered_df = df[
    (df["음식종류"].isin(selected_categories)) &       # 선택된 음식 종류
    (df["리뷰점수"] >= score_threshold) &              # 리뷰 점수 이상
    (df["덕화중과의_거리(km)"] <= dist_threshold)      # 거리 이하
].reset_index(drop=True)

# ─────────────────────────────────────────────
# 6. 하이라이트 카드 – 가장 가까운 & 최고 리뷰 식당
# ─────────────────────────────────────────────
st.subheader("🏆 하이라이트")

if filtered_df.empty:
    # 필터 결과가 없을 때 안내 메시지
    st.warning("조건에 맞는 식당이 없습니다. 필터를 조정해 보세요.")
else:
    # 가장 가까운 식당 (거리 최솟값)
    nearest = filtered_df.loc[filtered_df["덕화중과의_거리(km)"].idxmin()]
    # 리뷰 점수가 가장 높은 식당 (동점이면 첫 번째 행)
    top_rated = filtered_df.loc[filtered_df["리뷰점수"].idxmax()]

    col1, col2 = st.columns(2)

    with col1:
        st.markdown(
            f"""
            <div style="background-color:#e8f4f8; padding:16px; border-radius:12px;
                        border-left:5px solid #2196F3;">
                <h4 style="margin:0; color:#1565C0;">📍 가장 가까운 식당</h4>
                <h3 style="margin:6px 0 2px;">{nearest['식당이름']}</h3>
                <p style="margin:0; color:#555;">
                    {nearest['음식종류']} &nbsp;|&nbsp;
                    거리 <b>{nearest['덕화중과의_거리(km)']}km</b> &nbsp;|&nbsp;
                    리뷰 ⭐ <b>{nearest['리뷰점수']}</b>
                </p>
                <p style="margin:4px 0 0; font-size:0.85em; color:#777;">{nearest['주소']}</p>
            </div>
            """,
            unsafe_allow_html=True,
        )

    with col2:
        st.markdown(
            f"""
            <div style="background-color:#fff8e1; padding:16px; border-radius:12px;
                        border-left:5px solid #FF9800;">
                <h4 style="margin:0; color:#E65100;">⭐ 리뷰 최고 식당</h4>
                <h3 style="margin:6px 0 2px;">{top_rated['식당이름']}</h3>
                <p style="margin:0; color:#555;">
                    {top_rated['음식종류']} &nbsp;|&nbsp;
                    거리 <b>{top_rated['덕화중과의_거리(km)']}km</b> &nbsp;|&nbsp;
                    리뷰 ⭐ <b>{top_rated['리뷰점수']}</b>
                </p>
                <p style="margin:4px 0 0; font-size:0.85em; color:#777;">{top_rated['주소']}</p>
            </div>
            """,
            unsafe_allow_html=True,
        )

    st.markdown("<br>", unsafe_allow_html=True)

    # ─────────────────────────────────────────────
    # 7. 필터링된 식당 목록 테이블
    # ─────────────────────────────────────────────
    st.subheader(f"📋 식당 목록 ({len(filtered_df)}개)")
    st.caption("컬럼 헤더를 클릭하면 해당 기준으로 오름차순/내림차순 정렬됩니다.")

    # 표시용 데이터프레임 – 인덱스를 1부터 시작하도록 조정
    display_df = filtered_df.copy()
    display_df.index = display_df.index + 1  # 0-based → 1-based

    # st.dataframe: 컬럼 헤더 클릭으로 정렬 자동 지원
    st.dataframe(
        display_df,
        use_container_width=True,   # 화면 너비에 맞게 확장
        height=600,                 # 스크롤 가능한 고정 높이
        column_config={
            # 식당 이름 – 굵게 강조
            "식당이름": st.column_config.TextColumn("🏪 식당이름", width="medium"),
            # 음식 종류
            "음식종류": st.column_config.TextColumn("🍜 음식종류", width="small"),
            # 주소
            "주소": st.column_config.TextColumn("📌 주소", width="large"),
            # 리뷰 점수 – 별점 진행바로 시각화
            "리뷰점수": st.column_config.ProgressColumn(
                "⭐ 리뷰점수",
                min_value=0,
                max_value=5,
                format="%.1f점",
                width="small",
            ),
            # 거리 – 숫자 컬럼, 소수점 1자리
            "덕화중과의_거리(km)": st.column_config.NumberColumn(
                "📏 거리(km)",
                format="%.1f km",
                width="small",
            ),
        },
    )

    # ─────────────────────────────────────────────
    # 8. CSV 다운로드 버튼
    # ─────────────────────────────────────────────
    csv_data = filtered_df.to_csv(index=False, encoding="utf-8-sig")  # 한글 깨짐 방지
    st.download_button(
        label="📥 현재 목록 CSV로 내려받기",
        data=csv_data,
        file_name="덕화중_인근_식당_필터결과.csv",
        mime="text/csv",
    )
