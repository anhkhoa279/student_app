const data = [];

document.getElementById("tinhBtn").addEventListener("click", function() {
  const hoten = document.getElementById("hoten").value;
  const mssv = document.getElementById("mssv").value;
  const lop = document.getElementById("lop").value;
  const khoa = document.getElementById("khoa").value;
  const diemcong = parseFloat(document.getElementById("diemcong").value) || 0;
  const sobuoi = parseInt(document.getElementById("sobuoi").value) || 0;
  const diembt = parseFloat(document.getElementById("diembt").value) || 0;
  const diemgk = parseFloat(document.getElementById("diemgk").value) || 0;
  const diemck = parseFloat(document.getElementById("diemck").value) || 0;

  if (!hoten || !mssv || !lop) {
    alert("Vui lòng nhập đầy đủ thông tin sinh viên!");
    return;
  }

  // --- Tính điểm chuyên cần ---
  let diemcc = (sobuoi / 15) * 10;
  if (diemcc < 10 && diemcong > 0) {
    diemcc = Math.min(10, diemcc + diemcong);
  } else if (diembt < 10 && diemcong > 0) {
    diembt = Math.min(10, diembt + diemcong);
  }

  // --- Tính điểm quá trình ---
  const diemqt = (0.1 * diemcc) + (0.3 * diembt) + (0.6 * diemgk);

  // --- Tính điểm tổng kết ---
  const diemtong = (0.5 * diemqt) + (0.5 * diemck);

  // --- Phân loại ---
  let xeploai = "";
  if (diemtong >= 9) xeploai = "Xuất sắc";
  else if (diemtong >= 8) xeploai = "Giỏi";
  else if (diemtong >= 7) xeploai = "Khá";
  else if (diemtong >= 5.5) xeploai = "Trung bình";
  else if (diemtong >= 4) xeploai = "Yếu";
  else xeploai = "Kém";

  const ketqua = diemtong >= 5 ? "Đạt" : "Không đạt";

  // --- Xác suất (theo điểm tổng kết) ---
  const xacsuat = Math.min(1, Math.max(0, diemtong / 10)).toFixed(2);

  const sv = { hoten, mssv, lop, khoa, diemqt: diemqt.toFixed(2), diemtong: diemtong.toFixed(2), xeploai, ketqua, xacsuat };
  data.push(sv);
  updateTable();
});

function updateTable() {
  const tbody = document.querySelector("#ketquaTable tbody");
  tbody.innerHTML = "";
  data.forEach(sv => {
    const row = `<tr>
      <td>${sv.hoten}</td>
      <td>${sv.mssv}</td>
      <td>${sv.lop}</td>
      <td>${sv.khoa}</td>
      <td>${sv.diemqt}</td>
      <td>${sv.diemtong}</td>
      <td>${sv.xeploai}</td>
      <td>${sv.ketqua}</td>
      <td>${sv.xacsuat}</td>
    </tr>`;
    tbody.innerHTML += row;
  });
}

// --- Xuất CSV ---
document.getElementById("xuatBtn").addEventListener("click", function() {
  if (data.length === 0) {
    alert("Chưa có dữ liệu để xuất!");
    return;
  }
  let csv = "Họ tên,MSSV,Lớp,Khóa,Điểm quá trình,Điểm tổng kết,Xếp loại,Kết quả,Xác suất đạt\n";
  data.forEach(sv => {
    csv += `${sv.hoten},${sv.mssv},${sv.lop},${sv.khoa},${sv.diemqt},${sv.diemtong},${sv.xeploai},${sv.ketqua},${sv.xacsuat}\n`;
  });
  const blob = new Blob([csv], { type: 'text/csv;charset=utf-8;' });
  const url = URL.createObjectURL(blob);
  const link = document.createElement("a");
  link.href = url;
  link.download = "ketqua_sinhvien.csv";
  link.click();
});
