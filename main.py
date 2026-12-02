
import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go

# ----------------------------------
# 페이지 설정
# ----------------------------------
st.set_page_config(
    page_title="KBO 구단 투수력 분석",
    page_icon="⚾",
    layout="wide"
)

st.title("⚾ KBO 구단 투수력 분석")
st.subheader("팀 평균자책점(ERA)과 승수(W)의 상관관계 분석")

st.write(
    "2024~2026년 KBO 구단 기록을 활용하여 "
    "팀 평균자책점과 승수 사이의 관계를 분석합니다."
)

# ----------------------------------
# 1. KBO 기존 데이터
# ----------------------------------
records = [
    # 2024
    [87, 2, 55, 4.40, "KIA", 2024],
    [78, 2, 64, 4.68, "삼성", 2024],
    [76, 2, 66, 4.63, "LG", 2024],
    [74, 2, 68, 4.82, "두산", 2024],
    [72, 2, 70, 5.11, "KT", 2024],
    [72, 2, 70, 5.25, "SSG", 2024],
    [66, 4, 74, 5.05, "롯데", 2024],
    [66, 2, 76, 4.98, "한화", 2024],
    [61, 2, 81, 5.00, "NC", 2024],
    [58, 0, 86, 5.16, "키움", 2024],

    # 2025
    [85, 3, 56, 3.79, "LG", 2025],
    [83, 4, 57, 3.55, "한화", 2025],
    [75, 4, 65, 3.63, "SSG", 2025],
    [74, 2, 68, 4.12, "삼성", 2025],
    [71, 6, 67, 4.82, "NC", 2025],
    [71, 5, 68, 4.09, "KT", 2025],
    [66, 6, 72, 4.75, "롯데", 2025],
    [65, 4, 75, 4.66, "KIA", 2025],
    [61, 6, 77, 4.30, "두산", 2025],
    [47, 4, 93, 5.39, "키움", 2025],

    # 2026
    [83, 3, 58, 4.31, "삼성", 2026],
    [90, 5, 49, 4.14, "KT", 2026],
    [79, 2, 63, 4.27, "KIA", 2026],
    [78, 1, 65, 4.81, "LG", 2026],
    [73, 5, 66, 3.86, "두산", 2026],
    [65, 5, 74, 5.16, "SSG", 2026],
    [64, 3, 77, 4.72, "롯데", 2026],
    [64, 2, 78, 4.79, "NC", 2026],
    [57, 4, 83, 5.26, "한화", 2026],
    [50, 4, 90, 5.30, "키움", 2026]
]

df = pd.DataFrame(
    records,
    columns=["승수", "무승부", "패수", "팀ERA", "팀명", "연도"]
)

# ----------------------------------
# 2. 퓨처스리그 데이터
# ----------------------------------
futures_records = [
    ["울산웨일즈", 3.81, "남부"],
    ["NC", 3.98, "남부"],
    ["KT", 4.70, "남부"],
    ["롯데", 4.94, "남부"],
    ["KIA", 5.23, "남부"],
    ["삼성", 5.76, "남부"],
    ["상무", 4.23, "북부"],
    ["한화", 4.37, "북부"],
    ["LG", 4.66, "북부"],
    ["두산", 5.31, "북부"],
    ["SSG", 5.48, "북부"],
    ["고양", 5.57, "북부"]
]

futures_df = pd.DataFrame(
    futures_records,
    columns=["팀명", "ERA", "리그"]
)

# ----------------------------------
# 3. 시즌 선택
# ----------------------------------
st.sidebar.header("📊 분석 설정")

season = st.sidebar.selectbox(
    "분석할 시즌",
    ["전체 시즌", 2024, 2025, 2026]
)

if season == "전체 시즌":
    selected_df = df.copy()
else:
    selected_df = df[df["연도"] == season].copy()

# ----------------------------------
# 4. 주요 수치
# ----------------------------------
st.header("1. KBO 구단 기록 요약")

col1, col2, col3, col4 = st.columns(4)

col1.metric("분석 구단 수", f"{len(selected_df)}개")
col2.metric("평균 승수", f"{selected_df['승수'].mean():.1f}승")
col3.metric("평균 ERA", f"{selected_df['팀ERA'].mean():.2f}")
col4.metric(
    "상관계수",
    f"{selected_df['팀ERA'].corr(selected_df['승수']):.3f}"
)

st.dataframe(
    selected_df,
    use_container_width=True,
    hide_index=True
)

# ----------------------------------
# 5. 상관관계 분석
# ----------------------------------
st.header("2. ERA와 승수의 상관관계")

corr = selected_df["팀ERA"].corr(selected_df["승수"])

fig = px.scatter(
    selected_df,
    x="팀ERA",
    y="승수",
    color="연도",
    hover_name="팀명",
    text="팀명",
    title="팀 ERA와 승수의 관계",
    labels={
        "팀ERA": "팀 평균자책점(ERA)",
        "승수": "승수(W)",
        "연도": "시즌"
    }
)

# 추세선은 관계를 보여주는 용도
x = selected_df["팀ERA"].to_numpy()
y = selected_df["승수"].to_numpy()

if len(selected_df) >= 2:
    slope, intercept = np.polyfit(x, y, 1)
    line_x = np.linspace(x.min(), x.max(), 100)
    line_y = slope * line_x + intercept

    fig.add_trace(
        go.Scatter(
            x=line_x,
            y=line_y,
            mode="lines",
            name="전체적인 경향",
            line=dict(dash="dash")
        )
    )

fig.update_traces(textposition="top center")
fig.update_layout(height=520)

st.plotly_chart(fig, use_container_width=True)

st.write(f"**상관계수: {corr:.3f}**")

if corr < -0.5:
    st.info("ERA가 낮을수록 승수가 높아지는 경향이 비교적 뚜렷하게 나타납니다.")
elif corr < 0:
    st.info("ERA가 낮을수록 승수가 높아지는 음의 상관관계가 나타납니다.")
else:
    st.info("ERA와 승수 사이에 뚜렷한 음의 상관관계가 나타나지 않습니다.")

# ----------------------------------
# 6. 구단별 ERA 비교
# ----------------------------------
st.header("3. 구단별 평균자책점 비교")

era_chart = px.bar(
    selected_df.sort_values("팀ERA"),
    x="팀명",
    y="팀ERA",
    color="연도",
    barmode="group",
    title="시즌별 구단 ERA 비교",
    labels={
        "팀명": "구단",
        "팀ERA": "평균자책점(ERA)"
    }
)

st.plotly_chart(era_chart, use_container_width=True)

# ----------------------------------
# 7. 울산웨일즈 생존 가능성 분석
# ----------------------------------
st.divider()

st.header("4. 특별 분석: 울산웨일즈는 1군에서도 생존할 수 있을까?")

st.write(
    "퓨처스리그 ERA 1위인 울산웨일즈의 기록을 "
    "2026년 1군 구단 기록과 비교합니다."
)

question = st.text_input(
    "🔎 분석 질문",
    value="퓨처스리그 ERA 1위 울산웨일즈는 과연 1군에서도 생존할 수 있을까?"
)

st.subheader(question)

# 2026년 1군 데이터
kbo_2026 = df[df["연도"] == 2026].copy()

ulsan_era = 3.81
kbo_avg = kbo_2026["팀ERA"].mean()
kbo_min = kbo_2026["팀ERA"].min()
kbo_max = kbo_2026["팀ERA"].max()

# ERA 순위 계산
rank = 1 + (kbo_2026["팀ERA"] < ulsan_era).sum()

c1, c2, c3 = st.columns(3)

c1.metric("울산웨일즈 퓨처스 ERA", "3.81")
c2.metric("2026년 1군 평균 ERA", f"{kbo_avg:.2f}")
c3.metric("1군 구단과 비교한 ERA 순위", f"{rank}위")

# 1군과 울산웨일즈 ERA 비교
comparison_df = pd.concat([
    kbo_2026[["팀명", "팀ERA"]].rename(
        columns={"팀ERA": "ERA"}
    ).assign(구분="1군"),
    pd.DataFrame({
        "팀명": ["울산웨일즈"],
        "ERA": [ulsan_era],
        "구분": ["퓨처스리그"]
    })
], ignore_index=True)

comparison_df = comparison_df.sort_values("ERA")

comparison_fig = px.bar(
    comparison_df,
    x="팀명",
    y="ERA",
    color="구분",
    text="ERA",
    title="울산웨일즈와 2026년 1군 구단 ERA 비교",
    labels={
        "팀명": "구단",
        "ERA": "평균자책점"
    },
    color_discrete_map={
        "1군": "#4C78A8",
        "퓨처스리그": "#E45756"
    }
)

comparison_fig.update_traces(texttemplate="%{text:.2f}")
comparison_fig.update_layout(height=480)

st.plotly_chart(comparison_fig, use_container_width=True)

# ----------------------------------
# 8. 울산웨일즈 분석 결과
# ----------------------------------
st.subheader("📌 울산웨일즈의 1군 생존 가능성 살펴보기")

if ulsan_era < kbo_min:
    st.success(
        "울산웨일즈의 ERA 3.81은 2026년 1군 10개 구단의 "
        "ERA보다도 낮습니다. 투수력 지표만 놓고 보면 "
        "1군에서도 경쟁력을 보여줄 가능성이 있습니다."
    )
elif ulsan_era < kbo_avg:
    st.success(
        "울산웨일즈의 ERA는 1군 평균보다 낮습니다. "
        "ERA를 기준으로 보면 긍정적인 경쟁력을 가지고 있습니다."
    )
else:
    st.warning(
        "울산웨일즈의 ERA는 1군 평균보다 높습니다. "
        "1군에서 경쟁력을 갖추기 위해 추가적인 투수력 향상이 필요할 수 있습니다."
    )

st.markdown("**분석할 때 고려해야 할 점**")

st.write("""
- 울산웨일즈는 퓨처스리그 남부리그에서 ERA 3.81을 기록했습니다.
- 2026년 1군 구단의 ERA와 비교하면 투수력 지표가 상당히 좋은 편입니다.
- 하지만 퓨처스리그와 1군은 상대 타자의 수준과 경기 환경이 다릅니다.
- ERA만으로 실제 승수나 1군 잔류 가능성을 확정할 수는 없습니다.
- 타격, 수비, 선수층 등 다른 요소도 함께 살펴봐야 합니다.
""")

# ----------------------------------
# 9. 퓨처스리그 전체 ERA 순위
# ----------------------------------
st.subheader("퓨처스리그 전체 구단 ERA 기록")

futures_sorted = futures_df.sort_values("ERA")

futures_fig = px.bar(
    futures_sorted,
    x="팀명",
    y="ERA",
    color="리그",
    text="ERA",
    title="2026년 퓨처스리그 구단별 ERA",
    labels={
        "팀명": "구단",
        "ERA": "평균자책점"
    }
)

futures_fig.update_traces(texttemplate="%{text:.2f}")

st.plotly_chart(futures_fig, use_container_width=True)

st.dataframe(
    futures_sorted,
    use_container_width=True,
    hide_index=True
)

# ----------------------------------
# 10. 최종 분석의 한계
# ----------------------------------
st.divider()

st.header("5. 분석의 한계")

st.write("""
1. ERA와 승수는 관련이 있지만 승수는 타격과 수비의 영향을 받습니다.

2. 울산웨일즈의 ERA는 퓨처스리그 기록이므로 1군 구단의 ERA와
   완전히 동일한 조건에서 측정된 수치가 아닙니다.

3. 퓨처스리그 ERA 1위라는 사실만으로 1군에서도 좋은 성적을
   거둘 것이라고 단정할 수 없습니다.

4. 이번 분석은 실제 1군 성적을 예측하는 것이 아니라
   기존 기록을 비교하여 가능성을 살펴보는 분석입니다.
""")

st.caption(
    "자료: KBO 구단별 기록 및 퓨처스리그 구단별 기록. "
    "울산웨일즈의 1군 성적은 가정에 따른 비교 분석입니다."
)
