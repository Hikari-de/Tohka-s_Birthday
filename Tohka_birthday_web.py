import streamlit as st
import time

# --- CẤU HÌNH TRANG ---
st.set_page_config(page_title="Happy Birthday Tohka!", page_icon="🍞")

# --- PHẦN GIAO DIỆN MÀU TÍM (CSS) ---
st.markdown("""
<style>
    /* Đổi màu nền toàn trang sang tím nhạt */
    .stApp {
        background-color: #f3e5f5; 
    }
    
    /* Tạo viền tím đậm xung quanh trang web */
    .main {
        border: 10px solid #8e24aa;
        border-radius: 20px;
        padding: 20px;
    }

    /* Đổi màu tiêu đề */
    h1 {
        color: #6a1b9a !important;
        text-align: center;
    }

    /* Tùy chỉnh nút bấm */
    .stButton>button {
        background-color: #9c27b0;
        color: white;
        border-radius: 10px;
        border: 2px solid #4a148c;
        width: 100%;
    }
    
    .stButton>button:hover {
        background-color: #ba68c8;
        color: white;
    }
</style>
""", unsafe_allow_html=True)

# --- NỘI DUNG CHÍNH ---
def play_voice():
    # Link voice "Arigatou Shidou" - Bạn có thể thay bằng link voice khác nếu muốn
    voice_url = "https://www.animecharactersdatabase.com/quotesbycharacter.php?cid=54651&line_id=69290"
    
    # Tạo HTML ẩn để phát voice
    audio_html = f"""
        <audio autoplay>
            <source src="{voice_url}" type="audio/mp3">
        </audio>
    """
    # Hiển thị HTML để phát voice
    st.markdown(audio_html, unsafe_allow_html=True)

st.title("Happy Birthday Yatogami Tohka! 🍆🎂💜🎂")
st.image("https://wallpapercave.com/wp/wp5890279.jpg", caption="Yatogami Tohka from Date A Live Spirit Pledge.")

# --- PHẦN NHẬP LỜI CHÚC ---
st.subheader("✍️ Write your message:")
user_wish = st.text_input("Enter your greeting here:", placeholder="Example: Wish Tohka remain your waifu forever...")

# Nút bấm tặng quà
if st.button('Click here to send to Tohka'):
    play_voice()
    st.balloons()
    st.write(f"### Tohka: Thank for your wishes, Shidou! I love you! ")
    
    # Hiển thị lời chúc của người dùng nếu có nhập
    if user_wish:
        st.info(f"💌 Your Greeting: {user_wish}")
    

# Sidebar
st.sidebar.header("✨ Information")
st.sidebar.write("📅 Today: **10/4**")
st.sidebar.write("🍞 **Princess's day**.")
st.sidebar.write("💜 Color: **Purple Spirit**")