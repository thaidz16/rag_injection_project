# 🛡️ Indirect Prompt Injection in RAG Systems
*Mini-project: AI Security & Red Teaming Demo*

## 📖 Giới thiệu
Dự án này là một Proof of Concept (PoC) mô phỏng lại lỗ hổng **Indirect Prompt Injection** trong các hệ thống Trí tuệ nhân tạo (AI) sử dụng kiến trúc RAG (Retrieval-Augmented Generation). 
Người dùng có thể trực tiếp trải nghiệm cách AI bị thao túng bởi các "mã độc tàng hình" được giấu trong tài liệu PDF, đồng thời tìm hiểu các cơ chế phòng thủ (AI Firewall).

## 🚀 Tính năng nổi bật
- **Base RAG System:** Xây dựng luồng xử lý NLP với LangChain và Gemini.
- **Local Embeddings:** Sử dụng HuggingFace (`all-MiniLM-L6-v2`) đảm bảo an toàn dữ liệu.
- **Hacker View (X-Ray):** Tính năng chia đôi màn hình độc đáo để so sánh góc nhìn của Mắt người (PDF nguyên bản) và Mắt AI (Raw text chứa mã độc).
- **Defense in Depth:** Tích hợp nút bật/tắt AI Firewall để ngăn chặn các nỗ lực thao túng.

## 🛠️ Cài đặt & Chạy ứng dụng

**1. Clone dự án về máy**
```bash
git clone [https://github.com/Tencuaem/rag_injection_project.git](https://github.com/Tencuaem/rag_injection_project.git)
cd rag_injection_project