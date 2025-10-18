import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report
import joblib

# Đọc dữ liệu
df = pd.read_csv("students.csv")

# Hàm phân loại theo final_gpa
def classify(gpa):
    if gpa >= 9.0:
        return "Suất sắc"
    elif gpa >= 8.0:
        return "Giỏi"
    elif gpa >= 7.0:
        return "Khá"
    elif gpa >= 5.0:
        return "Trung bình"
    else:
        return "Kém"

# Thêm cột Result
df["Result"] = df["final_gpa"].apply(classify)

# Chia X và y
X = df.drop(["student_id", "Result"], axis=1)  # bỏ student_id & Result
y = df["Result"]

# Kiểm tra số mẫu từng lớp
print("Số mẫu mỗi lớp:\n", y.value_counts())

# Train/Test split (có stratify để cân bằng)
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

# Huấn luyện mô hình
model = RandomForestClassifier(random_state=42)
model.fit(X_train, y_train)

# Đánh giá
y_pred = model.predict(X_test)
print("\nBáo cáo phân loại:\n", classification_report(y_test, y_pred))

# Lưu model
joblib.dump(model, "student_model.pkl")
print("✅ Model đã được lưu thành student_model.pkl")
