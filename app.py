from flask import Flask, render_template, request, jsonify, send_file
import csv, os, math

app = Flask(__name__)

# --- HÀM TÍNH TOÁN ---
def tinh_diem_qua_trinh(diem_cong, so_buoi, diem_baitap, diem_giua_ky):
    chuyen_can = (so_buoi / 15) * 10
    if chuyen_can < 10:
        chuyen_can = min(10, chuyen_can + diem_cong)
    elif diem_baitap < 10:
        diem_baitap = min(10, diem_baitap + diem_cong)
    diem_qua_trinh = 0.1 * chuyen_can + 0.3 * diem_baitap + 0.6 * diem_giua_ky
    return round(diem_qua_trinh, 2)

def tinh_diem_tong_ket(diem_qua_trinh, diem_cuoi_ky):
    return round(0.5 * diem_qua_trinh + 0.5 * diem_cuoi_ky, 2)

def phan_loai_hoc_luc(diem):
    if diem >= 9:
        return "Xuất sắc"
    elif diem >= 8:
        return "Giỏi"
    elif diem >= 7:
        return "Khá"
    elif diem >= 6:
        return "Trung bình"
    elif diem >= 5:
        return "Yếu"
    else:
        return "Kém"

def pass_fail(diem):
    return "Đạt" if diem >= 5 else "Không đạt"

def tinh_xac_suat(diem_tong_ket):
    # công thức logistic nhẹ để ổn định giá trị
    return round(1 / (1 + math.exp(-0.8 * (diem_tong_ket - 5))), 2)

# --- ROUTE CHÍNH ---
@app.route('/')
def index():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    try:
        ten = request.form['ten']
        mssv = request.form['mssv']
        khoa = request.form['khoa']
        diem_cong = float(request.form['diem_cong'])
        so_buoi = float(request.form['so_buoi'])
        diem_baitap = float(request.form['diem_baitap'])
        diem_giua_ky = float(request.form['diem_giua_ky'])
        diem_cuoi_ky = float(request.form['diem_cuoi_ky'])

        diem_qua_trinh = tinh_diem_qua_trinh(diem_cong, so_buoi, diem_baitap, diem_giua_ky)
        diem_tong_ket = tinh_diem_tong_ket(diem_qua_trinh, diem_cuoi_ky)
        hoc_luc = phan_loai_hoc_luc(diem_tong_ket)
        ket_qua = pass_fail(diem_tong_ket)
        xac_suat_dat = tinh_xac_suat(diem_tong_ket)

        # --- GHI DỮ LIỆU RA FILE CSV ---
        file_path = "du_lieu_du_doan.csv"
        headers = ["Tên", "MSSV", "Khóa", "Điểm cộng", "Số buổi", "Điểm bài tập",
                   "Điểm giữa kỳ", "Điểm cuối kỳ",
                   "Điểm quá trình", "Điểm tổng kết", "Học lực", "Kết quả", "Xác suất đạt"]
        
         # Kiểm tra file có tồn tại không
        file_exists = os.path.isfile(file_path)

        # Mở file ở chế độ ghi có BOM để Excel đọc đúng tiếng Việt
        with open(file_path, mode='a', newline='', encoding='utf-8-sig') as f:
            writer = csv.writer(f)

            # Nếu file mới tạo → ghi tiêu đề cột
            if not file_exists or os.stat(file_path).st_size == 0:
                writer.writerow(headers)

            # Ghi thêm dòng dữ liệu
            writer.writerow([
                ten, mssv, khoa,
                diem_cong, so_buoi, diem_baitap, diem_giua_ky, diem_cuoi_ky,
                diem_qua_trinh, diem_tong_ket,
                hoc_luc, ket_qua, xac_suat_dat
            ])

        return jsonify({
            "diem_qua_trinh": diem_qua_trinh,
            "diem_tong_ket": diem_tong_ket,
            "du_doan_hoc_luc": hoc_luc,
            "du_doan_tot_nghiep": ket_qua,
            "xac_suat_dat": xac_suat_dat
        })
    except Exception as e:
        return jsonify({"error": str(e)})

# --- ROUTE TẢI FILE CSV ---
@app.route('/download')
def download():
    file_path = "du_lieu_du_doan.csv"
    if os.path.exists(file_path):
        return send_file(file_path, as_attachment=True)
    return "Chưa có dữ liệu để tải!", 404

if __name__ == '__main__':
    app.run(debug=True)
