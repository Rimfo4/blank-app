import streamlit as st
import random

# --- 페이지 설정 ---
st.set_page_config(
    page_title="숫자 맞추기 게임",
    page_icon="🎲"
)

# --- 세션 상태(Session State) 초기화 ---
# 앱이 처음 실행되거나 '새 게임 시작' 버튼을 누를 때 필요한 값들을 설정합니다.
if 'rand_num' not in st.session_state or st.button('새 게임 시작', key='new_game'):
    # 1부터 100 사이의 임의의 정수를 생성하여 세션 상태에 저장합니다.
    st.session_state.rand_num = random.randint(1, 100)
    # 사용자의 추측 기록을 저장할 리스트를 초기화합니다.
    st.session_state.guesses = []
    # 게임 상태를 '진행중'으로 설정합니다.
    st.session_state.game_over = False
    # 남은 시도 횟수를 5로 초기화합니다. (기회 제한 기능 추가)
    st.session_state.attempts_left = 5

# --- 앱 제목 ---
st.title("🎲 숫자를 맞춰라! (5번의 기회)")
st.write("컴퓨터가 1부터 100 사이의 숫자를 하나 골랐어요. 5번 안에 맞춰보세요!")

# --- 게임 로직 ---
# 게임이 종료되지 않았을 때만 입력 폼과 게임 정보를 보여줍니다.
if not st.session_state.game_over:
    # 남은 기회를 시각적으로 보여줍니다.
    st.info(f"남은 기회: {st.session_state.attempts_left}번")
    
    # st.form을 사용하면 '제출' 버튼을 누를 때만 앱이 다시 실행됩니다.
    with st.form(key='guess_form'):
        # 숫자 입력을 위한 위젯. 1부터 100까지의 값만 입력 가능합니다.
        user_guess = st.number_input(
            "여기에 숫자를 입력하세요:", 
            min_value=1, 
            max_value=100, 
            step=1,
            key='user_input'
        )
        
        # '제출' 버튼
        submit_button = st.form_submit_button(label='제출')

    # '제출' 버튼이 눌렸을 때
    if submit_button:
        # 먼저 사용자의 추측을 기록하고, 시도 횟수를 1 차감합니다.
        st.session_state.guesses.append(user_guess)
        st.session_state.attempts_left -= 1
        
        correct_num = st.session_state.rand_num
        
        # 1. 정답을 맞췄을 경우
        if user_guess == correct_num:
            st.success(f"🎉 정답입니다! 컴퓨터가 생각한 숫자는 {correct_num}이었어요!")
            st.balloons() # 정답을 맞추면 풍선 효과!
            st.session_state.game_over = True # 게임 상태를 '종료'로 변경

        # 2. 정답을 못 맞추고, 기회를 모두 소진했을 경우
        elif st.session_state.attempts_left == 0:
            st.error(f"GAME OVER! 아쉽네요. 정답은 {correct_num}이었습니다.")
            st.session_state.game_over = True # 게임 상태를 '종료'로 변경

        # 3. 정답을 못 맞췄지만, 아직 기회가 남았을 경우 (힌트 제공)
        elif user_guess < correct_num:
            st.warning(f"⬆️ UP! 더 큰 숫자입니다. (추측: {user_guess})")
        elif user_guess > correct_num:
            st.warning(f"⬇️ DOWN! 더 작은 숫자입니다. (추측: {user_guess})")
            
# --- 추측 기록 보여주기 ---
if st.session_state.guesses:
    st.write("---")
    st.write(f"**총 {len(st.session_state.guesses)}번 추측했어요!**")
    # 사용자가 추측한 숫자들을 보여줍니다.
    st.write("지금까지 추측한 숫자들:", ", ".join(map(str, st.session_state.guesses)))