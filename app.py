import streamlit as st
import pandas as pd
import numpy as np

# 페이지 제목
st.title('🚀 나의 첫 Streamlit 앱')

# 텍스트 입력 받기
name = st.text_input('이름을 입력하세요:', '홍길동')

# 입력받은 값 출력
if name:
    st.write(f'안녕하세요, **{name}**님! 방문을 환영합니다.')

# 간단한 데이터프레임과 차트
st.subheader('📊 샘플 데이터 차트')
chart_data = pd.DataFrame(
    np.random.randn(20, 3),
    columns=['A', 'B', 'C']
)

st.line_chart(chart_data)
