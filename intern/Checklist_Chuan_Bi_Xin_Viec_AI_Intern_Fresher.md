# CẨM NANG CHUẨN BỊ XIN VIỆC AI (INTERN / FRESHER) — DÀNH RIÊNG CHO HỒ SƠ CỦA BẠN

> **Đánh giá nhanh nền tảng hiện tại của bạn (CNTT2311 — HK9):**
> - **Điểm mạnh lớn:** GPA **3.57/4.0** (vượt xa ngưỡng lọc hồ sơ phổ biến 3.0–3.2/4.0 của các công ty công nghệ lớn), đang học năm cuối CNTT và có kinh nghiệm thực hành qua Python, IoT, Blockchain, GUI.
> - **Điểm cần vá gấp:** Tiếng Anh hiện tại (**IELTS 4.0**). Nhiều công ty sản phẩm/outsourcing lớn đòi hỏi TOEIC 550–700+ hoặc IELTS 6.0+ (hoặc đọc hiểu paper/tài liệu tiếng Anh mượt). Trong thời gian nâng tiếng Anh theo lộ trình 30 ngày lên 5.0+, hãy ưu tiên rèn **đọc tài liệu kỹ thuật tiếng Anh** và chuẩn bị **2–3 project có GitHub + Demo chạy thật**.

---

## 1. TẤT CẢ NHỮNG THỨ CẦN CÓ ĐỂ XIN VIỆC AI

### A. Điểm số & Học vấn (GPA)
- **Mức an toàn để qua vòng lọc:** Từ **3.0/4.0** trở lên với đa số công ty công nghệ; **3.2/4.0+** với các chương trình Fresher/FPT/Viettel/VNG.
- **Tình trạng của bạn:** **3.57/4.0** là **rất đẹp** (gần ngưỡng Xuất sắc 3.60). **Luôn ghi rõ `GPA: 3.57/4.0` lên đầu CV** để vượt vòng lọc hồ sơ tự động (ATS) và tạo ấn tượng học lực tốt ngay giây đầu tiên.

### B. Ngoại ngữ (Tiếng Anh / Tiếng Trung)
- **Thực tế tuyển dụng AI:** Hầu hết tài liệu thư viện (PyTorch, LangChain, Hugging Face), lỗi code và báo cáo kỹ thuật đều viết bằng tiếng Anh.
- **Chưa có IELTS 6.0 thì sao?**
  - **Không ghi `IELTS 4.0` vào CV** (vì dễ bị loại ngay ở vòng lọc nếu nhà tuyển dụng thấy dưới chuẩn). Thay vào đó, chỉ ghi khi đạt **IELTS >= 5.5–6.0** hoặc **TOEIC >= 650–700**; khi chưa thi lấy điểm cao thì ghi trung thực là: *"Technical English: Reading documentation & research papers; Basic spoken communication"*.
  - Đồng thời chạy song song lộ trình lên IELTS 5.0 -> 6.5 (hoặc cân nhắc thi **TOEIC 4 kỹ năng / Listening–Reading >= 650** nếu cần bằng nhanh hơn để nộp hồ sơ doanh nghiệp trong nước).

### C. Kiến thức nền tảng BẮT BUỘC (Phỏng vấn AI Intern hay hỏi nhất)
1. **Toán cho AI (hiểu bản chất, không cần giải tay đề thi đại học lại từ đầu):**
   - **Đại số tuyến tính:** Vector, ma trận, tích vô hướng (*dot product* — dùng trong Cosine Similarity của RAG & Attention), nhân ma trận, trị riêng cơ bản.
   - **Giải tích:** Đạo hàm riêng, quy tắc chuỗi (*Chain Rule*), cơ chế hoạt động của **Gradient Descent** & tại sao learning rate quá lớn/nhỏ lại hỏng mô hình.
   - **Xác suất & Thống kê:** Phân phối chuẩn, kỳ vọng/phương sai, định lý Bayes, Precision, Recall, F1-score, ROC-AUC, MSE/MAE, Cross-Entropy Loss.
2. **Lập trình & Cấu trúc dữ liệu / Giải thuật (DSA):**
   - **Python thuần thạo:** List/Dict comprehension, OOP, typing, xử lý file JSON/CSV/Regex, bất đồng bộ `async/await` (rất quan trọng khi gọi LLM API), môi trường ảo (`venv`/`conda`).
   - **DSA mức Easy -> Medium:** Array, HashMap, Two Pointers, Stack/Queue, BFS/DFS, đệ quy, độ phức tạp `Big-O`. Nhiều công ty sản phẩm (VNG, Momo, Shopee...) test coding vòng đầu bằng DSA trước khi hỏi AI!
   - **SQL cơ bản:** `SELECT`, `JOIN`, `GROUP BY`, `HAVING`, Window Functions cơ bản để truy vấn dữ liệu huấn luyện.

### D. Kiến thức Chuyên môn & Tech Stack theo 3 Ngách AI dễ xin việc nhất

Bạn **KHÔNG nên học dàn trải cả 3 ngách cùng lúc**. Chọn **1 ngách chính** để làm 2 dự án sâu + biết cơ bản 2 ngách còn lại:

| Ngách AI | Nhu cầu tuyển Intern/Fresher 2026 | Bộ công cụ & Kiến thức phải nắm |
|---|---|---|
| **1. AI Engineer / LLM & RAG** *(Khuyên chọn vì khớp xu hướng tuyển nhiều & dễ demo web nhất)* | **Rất cao** (hầu hết công ty phần mềm làm chatbot nội bộ, tra cứu tài liệu, AI Agent) | - **Nền tảng NLP:** Tokenization, Word Embeddings, Transformer architecture, Self-Attention.<br>- **LLM & RAG:** Prompt Engineering, Chunking strategies, Vector Database (`FAISS` / `Chroma` / `Qdrant`), Hybrid Search (BM25 + Dense), Reranking, Evaluation (`RAGAS`).<br>- **Fine-tuning nhẹ:** Hugging Face `transformers`, LoRA / QLoRA.<br>- **Backend đóng gói:** `FastAPI`, `Docker`, `Streamlit` hoặc React đơn giản để có giao diện chạy thử. |
| **2. Computer Vision (CV) / Edge AI** *(Rất hợp nếu bạn muốn nối với nền tảng IoT sẵn có)* | **Cao** (camera thông minh, kiểm tra lỗi sản phẩm nhà máy, giao thông, nông nghiệp thông minh) | - **Thư viện:** `OpenCV`, `PyTorch`, `Ultralytics YOLO` (v8/v11), `Tesseract` / `PaddleOCR`.<br>- **Kiến thức:** CNN (ResNet, MobileNet), Object Detection (IoU, mAP, NMS), Image Segmentation, Data Augmentation.<br>- **Tối ưu & Edge:** Xuất mô hình `ONNX`, `TensorRT`, quantization để chạy mượt trên CPU/Jetson/IoT. |
| **3. Machine Learning / Data Science** *(Phù hợp ngân hàng, bảo hiểm, TMĐT)* | **Trung bình – Cao** (nhưng cạnh tranh đông) | - **Thư viện:** `NumPy`, `Pandas`, `Scikit-learn`, `XGBoost`, `LightGBM`, `Matplotlib/Seaborn`.<br>- **Kiến thức:** EDA, xử lý missing values/outliers, Feature Engineering, Cross-validation, chống Overfitting/Data Leakage, mô hình cây quyết định & hồi quy. |

### E. Chứng chỉ (Cái nào ĐÁNG HỌC, cái nào KHÔNG CẦN TỐN TIỀN?)
- **Sự thật từ nhà tuyển dụng (HR & Tech Lead):** Chứng chỉ online Coursera/Udemy **CHỈ là điểm cộng phụ** giúp qua mắt HR nếu bạn chưa có kinh nghiệm đi làm; Tech Lead chấm **70% vào GitHub dự án thật + vòng vấn đáp kiến thức**. Đừng chi tiền mua chứng chỉ trôi nổi không có dự án đi kèm.
- **Nếu muốn học để lấy kiến thức chuẩn + ghi đẹp CV (có thể xin học bổng Financial Aid miễn phí trên Coursera):**
  1. *Machine Learning Specialization* (Andrew Ng — DeepLearning.AI / Stanford): chuẩn hóa nền tảng ML & toán trực quan.
  2. *Deep Learning Specialization* (DeepLearning.AI): nắm vững Backprop, CNN, Sequence models.
  3. *AWS Certified AI Practitioner* hoặc *Google Cloud Skills Boost (Generative AI)* — nếu định hướng triển khai cloud (tùy chọn).
  4. **Chứng chỉ ngoại ngữ uy tín (nên có nhất):** TOEIC >= 650–700+ hoặc IELTS >= 6.0+.

### F. Portfolio & GitHub — Thứ "CỨU" CV khi chưa từng đi làm
Tối thiểu phải có **2–3 dự án hoàn chỉnh** trên GitHub (đừng chỉ để file `.ipynb` tải từ Kaggle về rồi nộp!):
- **Tiêu chuẩn của 1 dự án "ăn tiền" trên GitHub:**
  1. Có **file `README.md` tiếng Anh rõ ràng**: Bài toán gì -> Kiến trúc hệ thống (sơ đồ flow) -> Tập dữ liệu -> **Chỉ số đo lường định lượng** (Accuracy/F1/mAP/Latency/Recall@K) -> Cách chạy (`docker compose up` hoặc `pip install -r requirements.txt`).
  2. **Có sản phẩm sờ được:** Gắn link demo (Hugging Face Spaces / Streamlit Cloud miễn phí) hoặc quay **video demo 60 giây** gắn ngay đầu `README.md`.
  3. **Code sạch, chia module:** Tách riêng `data/`, `src/`, `api/` (`FastAPI`), có `requirements.txt`, không đẩy file nặng hay API key lên GitHub.

---

## 2. HƯỚNG DẪN VIẾT CV CHUẨN CHO AI INTERN / FRESHER

### Quy tắc vàng về Hình thức (ATS-Friendly)
1. **Độ dài:** Đúng **1 trang A4** (sinh viên mới ra trường/Intern tuyệt đối không kéo 2–3 trang loãng).
2. **Ngôn ngữ:** Viết bằng **tiếng Anh** (với hầu hết vị trí AI). Dùng từ ngữ kỹ thuật chính xác, ngắn gọn, không sai chính tả.
3. **Bố cục 1 cột (Single-column):** Tránh dùng mẫu Canva nhiều cột, thanh % kỹ năng tự chấm (ví dụ *"Python 80%"* — nhà tuyển dụng rất ghét thanh % vô nghĩa này!) hoặc ảnh màu mè vì phần mềm lọc CV tự động (ATS) hay đọc lỗi.
4. **Xuất file PDF** đặt tên chuyên nghiệp: `NguyenVanA_AI_Engineer_Intern_CV.pdf`.

### Cấu trúc 6 mục chuẩn của 1 CV AI Intern (từ trên xuống dưới)
1. **Header (Thông tin liên hệ):** Họ tên to rõ, Vị trí ứng tuyển (*AI Engineer Intern* hoặc *Machine Learning Intern*), SĐT, Email nghiêm túc, Thành phố, và **3 link bắt buộc nên click được:** `GitHub` | `LinkedIn` | `Portfolio/Kaggle` (không để link trống hoặc link hỏng).
2. **Education (Đưa lên đầu vì bạn chưa có kinh nghiệm đi làm full-time & GPA 3.57 là lợi thế):**
   - Tên trường, Ngành Công nghệ Thông tin, Thời gian tốt nghiệp dự kiến (`2027`).
   - **GPA: 3.57 / 4.0** *(ghi rõ nếu nằm top % hoặc sắp đạt bằng Xuất sắc)*.
   - **Relevant Coursework:** Liệt kê các môn liên quan thẳng tới AI/Kỹ thuật: *Machine Learning, Artificial Intelligence, Data Structures & Algorithms, Linear Algebra, Probability & Statistics, Database Systems, IoT Systems*.
3. **Technical Skills (Phân nhóm rõ ràng, KHÔNG dùng thanh %):**
   - **Programming & Databases:** Python, SQL, C/C++ (hoặc Java/JS nếu có dùng).
   - **AI / ML Frameworks:** PyTorch, Scikit-learn, Pandas, NumPy, OpenCV, Hugging Face.
   - **LLM / Applied AI (theo ngách bạn chọn):** LangChain/LlamaIndex, RAG, FAISS/Chroma, Prompt Engineering, YOLO.
   - **Engineering & Tools:** Git/GitHub, FastAPI, Docker, Linux, Streamlit.
   - **Languages:** Vietnamese (Native), English (Technical reading & documentation; đang nâng lên IELTS 5.0–6.5).
4. **AI Projects (LINH HỒN CỦA CV — 2 đến 3 dự án chất lượng nhất):**
   - Mỗi dự án ghi theo công thức **Google XYZ**: *"Built/Implemented [X — làm gì] using [Y — công nghệ gì], achieving [Z — kết quả đo được bằng số]"*.
   - **Mỗi dự án tối đa 3–4 gạch đầu dòng**, bắt đầu bằng động từ mạnh: *Built, Designed, Fine-tuned, Evaluated, Deployed, Optimised, Reduced*.
   - **Luôn có con số:** Không viết *"Made a chatbot to answer PDF questions"* -> Viết *"Built an end-to-end RAG Q&A system over 500+ technical PDF pages using Python, PyMuPDF, FAISS, and FastAPI, achieving 88% answer relevance across 50 test queries with <2.5s average latency."*
5. **Experience / Academic & Extracurricular Activities (Nếu chưa đi làm công ty):**
   - Có thể ghi vị trí **Research Assistant / Lab Member / Teaching Assistant / Đồ án môn học tiêu biểu / Hackathon / CLB CNTT** (nhấn mạnh kỹ năng làm việc nhóm, giải quyết vấn đề, xử lý dữ liệu thật).
6. **Honors, Awards & Certifications (Ngắn gọn 2–4 dòng):**
   - Học bổng khuyến khích học tập (nếu GPA 3.57 bạn từng nhận học bổng, hãy ghi vào!), cuộc thi lập trình/AI, hoặc chứng chỉ Coursera/DeepLearning.AI đã hoàn thành.

---

## 3. LỘ TRÌNH HÀNH ĐỘNG 6–8 TUẦN TRƯỚC KHI RẢI CV

- **Tuần 1–2:** Ôn chắc Python OOP + Pandas/NumPy + làm 20 bài LeetCode Easy/Medium (Array, HashMap, Two Pointers) + ôn lại 10 câu hỏi lý thuyết ML nền tảng (Bias-Variance, Overfitting, Precision/Recall, Loss Function).
- **Tuần 3–5:** Hoàn thiện **2 dự án đinh** đẩy lên GitHub (gợi ý cực hợp với bạn: **Dự án 1 về RAG/Document Parsing** dựa trên kinh nghiệm làm việc với tài liệu/MinerU; **Dự án 2 kết hợp CV/YOLO hoặc Dự báo IoT** từ nền tảng HK9 của bạn). Đóng gói bằng `FastAPI` + giao diện `Streamlit` + `README.md` có số liệu đánh giá.
- **Tuần 6:** Điền thông tin thật vào file mẫu [Mau_CV_AI_Intern_ATS_Template.docx](file:///d:/CNTT2311/tailieuCNTT2311/intern/Mau_CV_AI_Intern_ATS_Template.docx), xuất PDF và nhờ người có kinh nghiệm hoặc gửi lên đây mình review từng chữ trước khi nộp!
- **Tuần 7–8:** Nộp hồ sơ theo lô (TopDev, ITviec, LinkedIn, trang tuyển dụng FPT/Viettel/VNG/startup AI) + luyện trả lời mock interview kỹ thuật 15–20 câu cốt lõi.
