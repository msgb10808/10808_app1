import streamlit as st

# 앱 제목 설정
st.title("🍿 영화관 세트 메뉴 조합기")
st.markdown("선택할 수 있는 모든 팝콘과 음료의 조합을 확인해보세요!")

# 1. 기존 데이터 옵션 정의
popcorn_options = ['기본', '캬라멜', '어니언']
drink_options = ['생수', '탄산음료']

# 구분을 위한 선 추가
st.divider()

# 2. 기존의 이중 for 루프 로직을 활용한 화면 출력
st.subheader("📋 전체 세트 메뉴 라인업")

# 스트림릿에서 깔끔하게 보여주기 위해 리스트에 저장 후 출력하거나 바로 st.write 사용
for popcorn in popcorn_options:
    for drink in drink_options:
        # 기존 print 대신 st.write 또는 st.success 등을 활용해 UI 구성
        st.write(f"✨ **세트 메뉴** : {popcorn} 팝콘 + {drink}")

# --- 
# 3. (보너스) 사용자가 직접 선택해보는 인터랙티브 기능 추가
st.divider()
st.subheader("🛒 내 맘대로 메뉴 고르기")

col1, col2 = st.columns(2)

with col1:
    user_popcorn = st.selectbox("팝콘을 선택하세요", popcorn_options)

with col2:
    user_drink = st.selectbox("음료를 선택하세요", drink_options)

st.success(f"🎵 내가 고른 조합: **{user_popcorn} 팝콘**과 **{user_drink}**을(를) 주문하시겠습니까?")
