import streamlit as st

# 1. 초기 데이터 및 상태(session_state) 설정
car_list = ["1234", "5678", "4321", "1506"]
time_list = [30, 60, 120, 200]
base_fee = 1500

if "car_found" not in st.session_state:
    st.session_state.car_found = False
    st.session_state.selected_car = ""
    st.session_state.parking_time = 0
    st.session_state.total_fee = 0

# 타이틀 및 상단 디자인
st.title("🚗 스마트 무인 정산시스템")
st.subheader("차량 번호를 입력하고 주차 요금을 정산하세요.")
st.divider()

# 2. 차량 번호 입력 섹션
input_car = st.text_input("차량 번호 네자리를 입력해주세요:", max_chars=4)

if st.button("차량 조회", type="primary"):
    if input_car in car_list:
        idx = car_list.index(input_car)
        st.session_state.car_found = True
        st.session_state.selected_car = car_list[idx]
        st.session_state.parking_time = time_list[idx]
        st.session_state.total_fee = (st.session_state.parking_time // 30) * base_fee
        st.success(f"🔍 차량이 확인되었습니다: {st.session_state.selected_car}")
    else:
        st.session_state.car_found = False
        st.error("❌ 잘못된 차량 번호입니다. 다시 입력해주세요.")

# 3. 정산 및 결제 섹션 (차량이 정상적으로 조회되었을 때만 표시)
if st.session_state.car_found:
    st.divider()
    st.markdown(f"### 📋 정산 정보")
    
    # 가독성을 위해 차량 정보를 표(DataFrame)나 깔끔한 텍스트로 안내
    st.info(
        f"**선택된 차량번호:** {st.session_state.selected_car}  \n"
        f"**총 주차시간:** {st.session_state.parking_time}분  \n"
        f"**청구 금액:** {st.session_state.total_fee:,}원"
    )
    
    # 금액 입력 위젯
    input_money = st.number_input("결제하실 금액을 입력해주세요 (원):", min_value=0, step=500)
    
    if st.button("결제하기"):
        if input_money >= st.session_state.total_fee:
            change = input_money - st.session_state.total_fee
            
            # 영수증 출력 양식
            st.success("🎉 결제가 완료되었습니다!")
            
            st.markdown("### 🧾 영수증")
            receipt_data = {
                "항목": ["차량 번호", "총 주차시간", "결제 금액", "받은 금액", "거스름돈"],
                "내용": [
                    f"{st.session_state.selected_car}", 
                    f"{st.session_state.parking_time}분", 
                    f"{st.session_state.total_fee:,}원", 
                    f"{input_money:,}원", 
                    f"{change:,}원"
                ]
            }
            st.dataframe(receipt_data, use_container_width=True, hide_index=True)
            
            st.warning("⚠️ 20분 내에 출차해주세요.")
            
            # 결제 완료 후 상태 초기화 (원할 경우 주석 해제)
            # st.session_state.car_found = False
        else:
            lack_money = st.session_state.total_fee - input_money
            st.error(f"💳 결제오류: 잔액이 {lack_money:,}원 부족합니다. 다시 시도해주십시오.")