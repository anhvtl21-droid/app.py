import streamlit as st
import streamlit.components.v1 as components

# Cấu hình trang rộng hết cỡ và ẩn thanh menu mặc định nếu muốn
st.set_page_config(page_title="Math-QuizLive Vibe", layout="wide")

# Ẩn khoảng trắng thừa của Streamlit để web hiển thị đẹp hơn
st.markdown(
    """
    <style>
        .block-container { padding: 0rem; max-width: 100%; }
        header { visibility: hidden; }
        iframe { width: 100%; height: 100vh; border: none; }
    </style>
    """,
    unsafe_allow_html=True,
)

# Đọc và hiển thị file index.html
with open("index.html", "r", encoding="utf-8") as f:
    html_code = f.read()

components.html(html_code, height=900, scrolling=True)
