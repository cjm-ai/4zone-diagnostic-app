import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

# --- 1. 페이지 기본 설정 ---
st.set_page_config(layout="wide", page_title="팀 조직문화 진단")

# --- 2. 데이터 저장을 위한 세션 상태 초기화 ---
if 'results' not in st.session_state:
    st.session_state.results = []

# --- 3. Zone 결정 함수 ---
def get_zone(perf_score, psy_score, threshold=5.5):
    if perf_score >= threshold and psy_score >= threshold:
        return "Learning Zone (학습/혁신)"
    elif perf_score < threshold and psy_score >= threshold:
        return "Comfort Zone (안주)"
    elif perf_score >= threshold and psy_score < threshold:
        return "Anxiety Zone (불안)"
    else:
        return "Apathy Zone (무관심)"

# --- 4. 사이드바: 사용자 입력 (체크리스트) ---
with st.sidebar:
    st.header("️📊 조직문화 진단")
    st.write("각 문항에 대해 1(전혀 그렇지 않다)부터 10(매우 그렇다)까지 점수를 매겨주세요.")
    user_name = st.text_input("이름을 입력하세요", "익명")

    # --- 심리적 안전감 6문항 ---
    st.subheader("심리적 안전감 (Psychological Safety)")
    # TODO: 아래 질문 내용은 실제 교육 내용에 맞게 수정해주세요.
    q1 = st.slider("Q1. 실수를 해도 팀에서 비난받지 않을 것이라고 믿는다.", 1, 10, 5)
    q2 = st.slider("Q2. 팀의 어려운 문제나 이슈에 대해 솔직하게 말할 수 있다.", 1, 10, 5)
    q3 = st.slider("Q3. 팀원들이 나의 고유한 강점과 재능을 존중하고 가치있게 여긴다.", 1, 10, 5)
    q4 = st.slider("Q4. 새로운 아이디어를 제안했을 때, 무시당하지 않을 것이라고 확신한다.", 1, 10, 5)
    q5 = st.slider("Q5. 도움이 필요할 때, 부담 없이 팀 동료나 리더에게 요청할 수 있다.", 1, 10, 5)
    q6 = st.slider("Q6. 나의 업무 방식이나 의견이 다르더라도 팀에서 불이익을 받지 않는다.", 1, 10, 5)

    # --- 성과 기준 6문항 ---
    st.subheader("성과 기준 (Performance Standards / Accountability)")
    # TODO: 아래 질문 내용은 실제 교육 내용에 맞게 수정해주세요.
    q7 = st.slider("Q7. 우리 팀은 서로에게 높은 수준의 성과를 기대하며, 이를 분명하게 공유한다.", 1, 10, 5)
    q8 = st.slider("Q8. 우리는 팀의 공동 목표 달성을 위해 각자가 맡은 역할에 강한 책임감을 느낀다.", 1, 10, 5)
    q9 = st.slider("Q9. 동료의 업무가 목표에 미달할 경우, 건설적인 피드백을 주고받는 문화가 있다.", 1, 10, 5)
    q10 = st.slider("Q10. 우리는 현실에 안주하지 않고, 지속적으로 더 나은 업무 방식을 찾기 위해 노력한다.", 1, 10, 5)
    q11 = st.slider("Q11. 논의는 치열하게 하더라도, 한번 결정된 사항은 모두가 한 마음으로 실행한다.", 1, 10, 5)
    q12 = st.slider("Q12. 우리 팀의 성과 기준은 항상 높게 유지되고 있다고 생각한다.", 1, 10, 5)
    
    submit_button = st.button("🚀 내 결과 확인하기")

# --- 5. 메인 화면 ---
st.title("긴장감의 역설: 불안이 아닌 학습으로")
st.write("개인과 팀의 현재 상태를 진단하고, 더 높은 성과를 내는 '학습/혁신 Zone'으로 나아가기 위한 방향을 모색해 보세요.")
# image.png 파일이 코드와 같은 위치에 있어야 합니다.
st.image("image.png", use_column_width=True)

# --- 6. 로직 처리 및 결과 출력 ---
if submit_button:
    # 각 6개 문항의 평균 점수 계산
    psychological_safety_score = (q1 + q2 + q3 + q4 + q5 + q6) / 6
    performance_standards_score = (q7 + q8 + q9 + q10 + q11 + q12) / 6
    zone = get_zone(performance_standards_score, psychological_safety_score)

    # 결과 저장 (동일 이름으로 제출 시 덮어쓰기)
    found = False
    for r in st.session_state.results:
        if r['이름'] == user_name:
            r.update({"심리적 안전감": psychological_safety_score, "성과 기준": performance_standards_score, "Zone": zone})
            found = True
            break
    if not found:
        st.session_state.results.append({"이름": user_name, "심리적 안전감": psychological_safety_score, "성과 기준": performance_standards_score, "Zone": zone})

    # 개인 결과 출력
    st.header(f"🌟 {user_name}님의 진단 결과")
    st.success(f"당신은 현재 **{zone}**에 있습니다!")
    col1, col2 = st.columns(2)
    col1.metric("심리적 안전감 점수", f"{psychological_safety_score:.2f} / 10")
    col2.metric("성과 기준 점수", f"{performance_standards_score:.2f} / 10")

# --- 7. 그룹 전체 결과 시각화 ---
if st.session_state.results:
    st.header("👥 우리 그룹 전체 결과")
    df = pd.DataFrame(st.session_state.results)
    fig = px.scatter(df, x="성과 기준", y="심리적 안전감", color="Zone", text="이름", hover_name="이름",
                     color_discrete_map={'Learning Zone (학습/혁신)': '#1f77b4', 'Comfort Zone (안주)': '#2ca02c', 'Anxiety Zone (불안)': '#d62728', 'Apathy Zone (무관심)': '#7f7f7f'},
                     title="팀 전체 분포도")
    
    threshold = 5.5
    fig.update_layout(xaxis_title="성과 기준 (Performance Standards)", yaxis_title="심리적 안전감 (Psychological Safety)",
                      xaxis=dict(range=[0, 11]), yaxis=dict(range=[0, 11]), height=600, legend_title_text='Zone')
    fig.add_vline(x=threshold, line_width=1, line_dash="dash", line_color="black")
    fig.add_hline(y=threshold, line_width=1, line_dash="dash", line_color="black")
    fig.add_annotation(x=9.5, y=9.5, text="<b>Learning</b>", showarrow=False, font=dict(color="#1f77b4", size=15))
    fig.add_annotation(x=2.5, y=9.5, text="<b>Comfort</b>", showarrow=False, font=dict(color="#2ca02c", size=15))
    fig.add_annotation(x=9.5, y=2.5, text="<b>Anxiety</b>", showarrow=False, font=dict(color="#d62728", size=15))
    fig.add_annotation(x=2.5, y=2.5, text="<b>Apathy</b>", showarrow=False, font=dict(color="#7f7f7f", size=15))
    fig.update_traces(textposition='top center', textfont_size=10)
    
    st.plotly_chart(fig, use_container_width=True)
    st.subheader("진단 결과 데이터")
    st.dataframe(df.style.format({"심리적 안전감": "{:.2f}", "성과 기준": "{:.2f}"}))
else:
    st.info("아직 진단 결과가 없습니다. 왼쪽 사이드바에서 첫 진단을 시작해 주세요.")
