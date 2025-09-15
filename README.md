
<img width="432" height="718" alt="Screen Shot 2025-09-15 at 10 47 08" src="https://github.com/user-attachments/assets/b3e307a7-7bb3-4fe1-9e7d-a736627917d5" />



# 💳 Ứng dụng Dự đoán Rủi ro Tín dụng

Ứng dụng web được xây dựng bằng **Streamlit** và mô hình **XGBoost** đã huấn luyện, dùng để dự đoán khả năng vỡ nợ của khách hàng dựa trên dữ liệu tài chính.

---

## 📂 Cấu trúc thư mục

credit_risk_app_full/
│── app.py # Code chính của ứng dụng
│── requirements.txt # Danh sách thư viện cần cài
│── xgb_final_model.joblib # Mô hình XGBoost đã huấn luyện
│── preprocessor.joblib # Bộ tiền xử lý dữ liệu
│── feature_names.csv # Danh sách các đặc trưng đầu vào

yaml
Sao chép mã

---

## 🚀 Cách chạy ứng dụng

### 1. Giải nén project
Tải file `credit_risk_app_full.zip` và giải nén.

### 2. Mở Terminal / CMD và di chuyển vào thư mục
```bash
cd path/to/credit_risk_app_full
3. (Khuyên dùng) Tạo môi trường ảo
bash
Sao chép mã
python -m venv venv
Windows:

bash
Sao chép mã
venv\Scripts\activate
macOS/Linux:

bash
Sao chép mã
source venv/bin/activate
4. Cài đặt thư viện
bash
Sao chép mã
pip install -r requirements.txt
5. Chạy ứng dụng bằng Streamlit
bash
Sao chép mã
streamlit run app.py
6. Mở trình duyệt
Sau khi chạy, terminal sẽ hiển thị địa chỉ:

nginx
Sao chép mã
Local URL: http://localhost:8501
👉 Mở trình duyệt và truy cập http://localhost:8501

🧾 Input dữ liệu
Ứng dụng yêu cầu nhập các thông tin khách hàng (theo cột trong feature_names.csv), ví dụ:

Tuổi

Thu nhập hàng tháng

Tỷ lệ nợ / thu nhập

Số lần trễ hạn (30–59 ngày, 60–89 ngày, ≥90 ngày)

Số khoản vay bất động sản

Số người phụ thuộc

...

📊 Output dự đoán
Kết quả dự đoán: Khách hàng có/không có nguy cơ vỡ nợ.

Xác suất dự đoán: Tỷ lệ phần trăm mô hình ước tính.

Thông tin đã nhập: Bảng hiển thị lại toàn bộ input để so sánh.

🧪 Demo nhanh với dữ liệu mẫu
Khi chạy ứng dụng, bạn có thể thử nhập dữ liệu như sau để kiểm tra:

Tuổi: 35

Thu nhập hàng tháng: 5000

Tỷ lệ nợ / thu nhập: 0.25

Số lần trễ hạn 30–59 ngày: 1

Số lần trễ hạn 60–89 ngày: 0

Số lần trễ hạn ≥90 ngày: 0

Số khoản vay bất động sản: 2

Số người phụ thuộc: 1

👉 Kết quả dự đoán sẽ hiển thị:

Có nguy cơ vỡ nợ hay không

Xác suất dự đoán %

Bảng dữ liệu bạn đã nhập

🛠 Công nghệ sử dụng
Streamlit

Pandas

Scikit-learn

XGBoost

Joblib

