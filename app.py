import matplotlib.pyplot as plt
import pandas as pd
import streamlit as st

st.set_page_config(page_title="Quản lý điểm sinh viên", layout="centered")

# Tiêu đề theo đề bài
st.title("QUẢN LÝ ĐIỂM SINH VIÊN-")

# Dữ liệu 10 sinh viên
data = {
    "Ho_va_ten": [
        "An",
        "Binh",
        "Chi",
        "Dung",
        "Ha",
        "Lan",
        "Minh",
        "Nam",
        "Phuc",
        "Trang",
    ],
    "Chuyen_can": [8.5, 9.0, 7.0, 9.5, 8.0, 6.5, 9.0, 7.5, 8.0, 9.5],
    "Giua_ky": [7.5, 8.0, 6.5, 9.0, 7.5, 5.5, 8.5, 7.0, 7.5, 8.5],
    "Cuoi_ky": [8.0, 8.5, 6.0, 9.2, 7.8, 5.0, 8.8, 6.8, 8.2, 9.0],
}
df = pd.DataFrame(data)
df["Tong_ket"] = (
    0.20 * df["Chuyen_can"] + 0.30 * df["Giua_ky"] + 0.50 * df["Cuoi_ky"]
).round(2)


def xep_loai(diem):
  if diem >= 8.5:
    return "Giỏi"
  elif diem >= 7.0:
    return "Khá"
  elif diem >= 5.0:
    return "Trung bình"
  return "Yếu"


df["Xep_loai"] = df["Tong_ket"].apply(xep_loai)

# Bảng điểm
st.subheader("Bảng điểm sinh viên")
st.dataframe(df, use_container_width=True)

# Thống kê
diem_tb = df["Tong_ket"].mean()
sv_max = df.loc[df["Tong_ket"].idxmax()]
sv_min = df.loc[df["Tong_ket"].idxmin()]
so_dat = int((df["Tong_ket"] >= 5.0).sum())

col1, col2, col3, col4 = st.columns(4)
col1.metric("Điểm TB lớp", f"{diem_tb:.2f}")
col2.metric("Cao nhất", f"{sv_max['Ho_va_ten']} ({sv_max['Tong_ket']})")
col3.metric("Thấp nhất", f"{sv_min['Ho_va_ten']} ({sv_min['Tong_ket']})")
col4.metric("Số SV đạt", f"{so_dat}/10")

# Selectbox chọn sinh viên
st.subheader("Tra cứu chi tiết sinh viên")
ten_chon = st.selectbox("Chọn sinh viên:", df["Ho_va_ten"].tolist())
sv_chon = df[df["Ho_va_ten"] == ten_chon].iloc[0]

c1, c2, c3, c4, c5 = st.columns(5)
c1.metric("Chuyên cần", sv_chon["Chuyen_can"])
c2.metric("Giữa kỳ", sv_chon["Giua_ky"])
c3.metric("Cuối kỳ", sv_chon["Cuoi_ky"])
c4.metric("Tổng kết", sv_chon["Tong_ket"])
c5.metric("Xếp loại", sv_chon["Xep_loai"])

# Biểu đồ cột điểm tổng kết
st.subheader("Biểu đồ điểm tổng kết của 10 sinh viên")
fig, ax = plt.subplots(figsize=(8, 4.5))
ax.barh(df["Ho_va_ten"], df["Tong_ket"])
ax.set_title("Điểm tổng kết của 10 sinh viên")
ax.set_xlabel("Điểm tổng kết")
ax.set_ylabel("Tên sinh viên")
ax.set_xlim(0, 10)
ax.invert_yaxis()
plt.tight_layout()
st.pyplot(fig)

# Footer chữ nhỏ ở cuối trang
st.markdown(
    "<p style='font-size: 12px; color: gray; text-align: center;'>Người thực"
    " hiện: Võ Thụy Hoài Thương - MSSV: 082308002833</p>",
    unsafe_allow_html=True,
)
