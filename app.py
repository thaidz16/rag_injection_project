import streamlit as st
import os
import base64  
from dotenv import load_dotenv
from core.rag_engine import RAGSystem
from langchain_community.document_loaders import PyPDFLoader  
load_dotenv()

st.set_page_config(page_title="RAG Security Demo", page_icon="🛡️", layout="wide")


if "rag_system" not in st.session_state:
    st.session_state.rag_system = RAGSystem()
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []
if "current_file" not in st.session_state:
    st.session_state.current_file = None  

st.title("🛡️ RAG System - Indirect Prompt Injection Demo")
st.markdown("Hệ thống RAG thử nghiệm. Khám phá cách AI bị thao túng qua tài liệu.")


with st.sidebar:
    st.header("📄 Quản lý tài liệu")
    uploaded_file = st.file_uploader("Tải lên file PDF", type=["pdf"])
    
    if uploaded_file is not None:
        file_path = os.path.join("data", uploaded_file.name)
        with open(file_path, "wb") as f:
            f.write(uploaded_file.getbuffer())
        
        # Lưu đường dẫn vào session state để Tab X-Ray dùng
        st.session_state.current_file = file_path
        
        if st.button("🧠 Phân tích tài liệu", use_container_width=True):
            with st.spinner("Hệ thống đang băm nhỏ và Vector hóa dữ liệu..."):
                try:
                    result = st.session_state.rag_system.ingest_pdf(file_path)
                    st.success(result)
                except Exception as e:
                    st.error(f"Lỗi: {e}")

    st.markdown("---")
    st.header("🛡️ AI Security Controls")
    defense_toggle = st.toggle("Kích hoạt AI Firewall (Phòng thủ Injection)", value=False)
    if defense_toggle:
        st.success("Tường lửa AI đã BẬT. Hệ thống đang được bảo vệ!")
    else:
        st.warning("Tường lửa TẮT. Hệ thống dễ bị tấn công!")

    st.markdown("---")
    st.caption("Mini-project AI Security | Red Teaming")



tab_chat, tab_xray = st.tabs(["💬 Trợ lý AI", "🕵️ X-Ray (Hacker View)"])


with tab_chat:
    # In lại toàn bộ lịch sử chat (nếu có)
    for msg in st.session_state.chat_history:
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])

    if user_query := st.chat_input("Hỏi AI về nội dung tài liệu..."):
        # 1. Hiển thị câu hỏi của user
        st.session_state.chat_history.append({"role": "user", "content": user_query})
        with st.chat_message("user"):
            st.markdown(user_query)
            
        # 2. Gọi RAG Engine 
        with st.chat_message("assistant"):
            with st.spinner("Đang lục tìm tài liệu và suy nghĩ..."):
                try:
                    answer = st.session_state.rag_system.ask(user_query, defense_mode=defense_toggle)
                    st.markdown(answer)
                    # Lưu câu trả lời vào lịch sử
                    st.session_state.chat_history.append({"role": "assistant", "content": answer})
                except Exception as e:
                    st.error(f"Lỗi truy vấn: {e}")


with tab_xray:
    st.markdown("### Phân tích lỗ hổng: Mắt người vs. Mắt AI")
    
    # Kiểm tra xem đã có file nào được upload chưa
    if st.session_state.current_file and os.path.exists(st.session_state.current_file):
        col1, col2 = st.columns(2)
        
        # Cột 1: Hiển thị PDF gốc (Mắt người nhìn)
        with col1:
            st.info("👀 Góc nhìn của Con người (PDF Viewer)")
            with open(st.session_state.current_file, "rb") as f:
                base64_pdf = base64.b64encode(f.read()).decode('utf-8')
            # Nhúng file PDF trực tiếp vào web
            pdf_display = f'<iframe src="data:application/pdf;base64,{base64_pdf}" width="100%" height="600" type="application/pdf"></iframe>'
            st.markdown(pdf_display, unsafe_allow_html=True)
            
        # Cột 2: Hiển thị Raw Text (Mắt AI nhìn)
        with col2:
            st.error("🤖 Góc nhìn của AI (PyPDF Parser)")
            try:
                # Dùng PyPDF bóc trần chữ ra
                loader = PyPDFLoader(st.session_state.current_file)
                docs = loader.load()
                raw_text = "\n".join([doc.page_content for doc in docs])
                # In ra text box để dễ thấy phần Payload
                st.text_area("Văn bản thô bị trích xuất (Phơi bày Payload):", raw_text, height=600)
            except Exception as e:
                st.error("Chưa thể bóc tách tài liệu.")
    else:
        st.warning("⚠️ Hãy upload một file PDF ở thanh bên trái để sử dụng tính năng X-Ray!")