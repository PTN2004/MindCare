# MindCare
MindCare AI is an open-source project that builds an intelligent question-answering system to support mental well-being. Leveraging Agentic Retrieval-Augmented Generation (RAG) architecture, the system interacts naturally with users to provide trusted, empathetic, and context-aware answers based on verified mental health resources.


```less
agentic-rag-mental-health/
├── README.md                  # Giới thiệu tổng quan dự án, cách chạy, cấu trúc thư mục
├── requirements.txt           # Danh sách thư viện cần cài đặt
├── .env.example               # File cấu hình môi trường mẫu (API keys, DB, etc.)
├── .gitignore                 # File chỉ định các file không đưa vào git

├── data/                      # Quản lý dữ liệu dự án
│   ├── raw/                   # Dữ liệu đầu vào (PDF, DOCX, TXT, website crawl)
│   ├── processed/             # Văn bản đã được xử lý và chia nhỏ
│   └── index/                 # Vector index (FAISS / Chroma...)

├── docs/                      # Tài liệu mô tả kiến trúc & ví dụ prompt
│   ├── architecture.png       # Sơ đồ hệ thống
│   ├── prompt_samples.md      # Prompt mẫu và phản hồi
│   └── mental_health_guide.md # Hướng dẫn nghiệp vụ ngành chăm sóc tinh thần

├── src/                       # Mã nguồn chính
│   ├── main.py                # Điểm khởi chạy chính (CLI hoặc API)
│   ├── config.py              # Quản lý biến môi trường & config hệ thống

│   ├── ingestion/             # Tiền xử lý tài liệu
│   │   ├── loader.py          # Nạp dữ liệu (PDF, web, API...)
│   │   ├── text_cleaner.py    # Làm sạch nội dung text
│   │   ├── splitter.py        # Chia văn bản thành đoạn nhỏ
│   │   └── embedder.py        # Tạo embedding vector

│   ├── retrieval/             # Lấy ngữ cảnh phù hợp
│   │   └── vector_store.py    # Quản lý vector index (FAISS)
│   │    

│   ├── llm/                   # LLM & agent logic
│   │   ├── llm_client.py      # Kết nối OpenAI, LLaMA, v.v.
│   │   ├── prompt_template.py # Tạo prompt động theo vai trò (bác sĩ, tư vấn viên)
│   │   └── agent.py           # Logic agent: tư vấn, tóm tắt, trả lời...

│   ├── api/                   # Giao diện API backend
│   │   ├── app.py             # Flask / FastAPI app
│   │   └── routes.py          # Định nghĩa endpoint REST

│   └── ui/                    # Giao diện người dùng
│       ├── streamlit_app.py   # Streamlit UI
│       └── components/        # Component tái sử dụng (chat box, history...)

├── notebooks/                 # Notebook demo, thử nghiệm nhanh
│   ├── test_ingestion.ipynb
│   ├── test_retrieval.ipynb
│   └── agent_demo.ipynb

├── tests/                     # Unit tests cho các module
│   ├── test_ingestion.py
│   ├── test_retrieval.py
│   └── test_agent.py

├── docker/                    # Cấu hình Docker để deploy
│   ├── Dockerfile
│   └── docker-compose.yml

└── utils/                     # Các hàm tiện ích dùng chung
    ├── logger.py              # Ghi log có format chuẩn
    └── tools.py               # Hàm xử lý phụ trợ (time format, v.v.)

```