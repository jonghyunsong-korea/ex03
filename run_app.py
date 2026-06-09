import streamlit as st

# 1. 페이지 정의 (main-lamma2.py를 default=True로 지정)
main_page = st.Page("main-lamma2.py", title="인공지능 시인 (Llama2)", icon="🤖", default=True)
other_page = st.Page("other_file.py", title="기존 다른 페이지", icon="📄")

# 2. 네비게이션 실행
pg = st.navigation([main_page, other_page])
pg.run()