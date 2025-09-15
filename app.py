import streamlit as st
import pandas as pd
import joblib

# Load model và preprocessor
model = joblib.load("xgb_final_model.joblib")
preprocessor = joblib.load("preprocessor.joblib")

# Đọc danh sách feature, auto detect cột
df_features = pd.read_csv("feature_names.csv")
if df_features.shape[1] == 1:
    feature_names = df_features.iloc[:, 0].tolist()
else:
    feature_names = df_features[df_features.columns[0]].tolist()

st.title("💳 Ứng dụng Dự đoán Rủi ro Tín dụng")
st.write("Nhập thông tin khách hàng để dự đoán khả năng vỡ nợ dựa trên mô hình XGBoost.")

# Dictionary để dịch tên cột sang tiếng Việt
feature_labels = {
    "RevolvingUtilizationOfUnsecuredLines": "Tỷ lệ sử dụng tín dụng quay vòng",
    "age": "Tuổi",
    "NumberOfTime30-59DaysPastDueNotWorse": "Số lần trễ hạn 30–59 ngày",
    "DebtRatio": "Tỷ lệ nợ / thu nhập hàng tháng",
    "MonthlyIncome": "Thu nhập hàng tháng",
    "NumberOfOpenCreditLinesAndLoans": "Số tài khoản tín dụng/cho vay đang mở",
    "NumberOfTimes90DaysLate": "Số lần trễ hạn ≥ 90 ngày",
    "NumberRealEstateLoansOrLines": "Số khoản vay bất động sản",
    "NumberOfTime60-89DaysPastDueNotWorse": "Số lần trễ hạn 60–89 ngày",
    "NumberOfDependents": "Số người phụ thuộc",
}

# Form nhập liệu
st.subheader("📋 Nhập thông tin khách hàng")
user_input = {}

for feature in feature_names:
    # Lấy giá trị cũ (nếu có) để không reset sau khi dự đoán
    default_value = st.session_state.get(feature, 0.0)
    value = st.number_input(feature_labels.get(feature, feature), value=float(default_value))
    user_input[feature] = value
    st.session_state[feature] = value  # Lưu lại để giữ nguyên

# Khi bấm nút Dự đoán
if st.button("🔮 Dự đoán"):
    input_df = pd.DataFrame([user_input])

    # Tiền xử lý
    X_processed = preprocessor.transform(input_df)

    # Dự đoán
    prediction = model.predict(X_processed)[0]
    probability = model.predict_proba(X_processed)[0][1]

    st.subheader("📊 Kết quả dự đoán")
    if prediction == 1:
        st.error(f"⚠️ Khách hàng có NGUY CƠ VỠ NỢ cao (Xác suất: {probability:.2f})")
    else:
        st.success(f"✅ Khách hàng ÍT có nguy cơ vỡ nợ (Xác suất: {probability:.2f})")

    # Hiển thị lại toàn bộ input đã nhập để so sánh
    st.subheader("📌 Thông tin khách hàng đã nhập")
    st.dataframe(input_df)
