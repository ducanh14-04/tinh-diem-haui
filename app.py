import streamlit as st
import pandas as pd
from logic import Mon_hoc, tinh_GPA, tinh_CPA

st.set_page_config(page_title="Tính Điểm KTHP & GPA HaUI", layout="wide")
st.title("Tính Điểm KTHP & GPA HaUI")

if "ds_mon" not in st.session_state:
    st.session_state.ds_mon = []

def dinh_dang_diem_can(diem):
    if diem > 10:
        return "Không thể (>10)"
    elif diem <= 0:
        return "Đã đạt (<=0)"
    return diem

with st.sidebar:
    st.header("Thông tin tích lũy cũ")
    tin_cu = st.number_input("Số tín chỉ tích lũy cũ", min_value=0, value=0, step=1)
    cpa_cu = st.number_input("CPA tích lũy cũ", min_value=0.0, max_value=4.0, value=0.0, step=0.01)
    if st.button("Xóa toàn bộ môn đã nhập"):
        st.session_state.ds_mon = []
        st.rerun()

da_co_diem_thi = st.toggle("Môn này đã có điểm thi KTHP", value=False)

with st.form("form_them_mon"):
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        ten_mon = st.text_input("Tên môn học", placeholder="VD: Toán rời rạc")
        so_tin = st.number_input("Số tín chỉ", min_value=1, max_value=10, value=3, step=1)
    with col2:
        tx1 = st.number_input("Điểm TX1", min_value=0.0, max_value=10.0, value=8.0, step=0.5)
        he_so_tx1 = st.number_input("Hệ số TX1", min_value=0.0, max_value=1.0, value=0.15, step=0.05)
    with col3:
        tx2 = st.number_input("Điểm TX2", min_value=0.0, max_value=10.0, value=8.0, step=0.5)
        he_so_tx2 = st.number_input("Hệ số TX2", min_value=0.0, max_value=1.0, value=0.15, step=0.05)
    with col4:
        trong_so_kthp = st.selectbox("Trọng số thi KTHP", [0.7, 0.6, 0.5], index=0)
        if da_co_diem_thi:
            diem_kthp = st.number_input("Nhập điểm thi KTHP", min_value=0.0, max_value=10.0, value=8.0, step=0.1)
        else:
            diem_kthp = None
            st.info("Chế độ dự đoán điểm cần thi")

    tinh_gpa = st.checkbox("Tính môn này vào GPA/CPA", value=True)
    nut_them = st.form_submit_button("Thêm / Cập nhật môn học")

    if nut_them:
        ten_sach = ten_mon.strip()
        if not ten_sach:
            st.warning("Bạn chưa nhập tên môn học!")
        elif he_so_tx1 + he_so_tx2 == 0:
            st.warning("Tổng hệ số TX1 và TX2 phải lớn hơn 0!")
        else:
            mon_moi = Mon_hoc(ten_sach, so_tin, [he_so_tx1, he_so_tx2], tx1, tx2, trong_so_kthp, tinh_gpa, diem_kthp)
            vi_tri_trung = None
            for i, mon_cu in enumerate(st.session_state.ds_mon):
                if mon_cu.ten_mon_hoc.strip().lower() == ten_sach.lower():
                    vi_tri_trung = i
                    break

            if vi_tri_trung is not None:
                st.session_state.ds_mon[vi_tri_trung] = mon_moi
                st.success(f"Đã cập nhật đè thông tin môn {ten_sach}!")
            else:
                st.session_state.ds_mon.append(mon_moi)
                st.success(f"Đã thêm môn {ten_sach}!")

if st.session_state.ds_mon:
    st.subheader("Bảng kết quả & Dự đoán điểm thi KTHP")
    cac_moc_chon = st.multiselect(
        "Chọn các mốc điểm muốn xem cần thi bao nhiêu (D là qua môn):",
        ["A", "B+", "B", "C+", "C", "D+", "D"],
        default=["A", "B+", "B", "C", "D"]
    )

    du_lieu_bang = []
    for mon in st.session_state.ds_mon:
        kq = mon.diem_tong_ket()
        can_dat = mon.can_bao_nhieu_diem_KTHP()
        dong = {
            "Môn học": mon.ten_mon_hoc,
            "Tín chỉ": mon.so_tin_chi,
            "TB TX": round(mon.tinh_diem_trung_binh(), 2),
            "Điểm KTHP": mon.diem_KTHP if mon.diem_KTHP is not None else "Chưa thi",
            "Tổng kết (10)": kq["he_10"] if kq else "-",
            "Điểm chữ": kq["chu"] if kq else "-",
            "Hệ 4": kq["he_4"] if kq else "-"
        }
        for moc in cac_moc_chon:
            ten_cot = "Qua môn (D)" if moc == "D" else f"Cần thi {moc}"
            dong[ten_cot] = dinh_dang_diem_can(can_dat[moc])
        du_lieu_bang.append(dong)

    df = pd.DataFrame(du_lieu_bang)
    df.index = range(1, len(df) + 1)
    st.dataframe(df, use_container_width=True)

    # Khu vực cập nhật nhanh điểm KTHP hoặc xóa môn lẻ
    st.subheader("Cập nhật nhanh điểm KTHP (giữ nguyên TX cũ)")
    ds_ten = [mon.ten_mon_hoc for mon in st.session_state.ds_mon]
    c1, c2, c3, c4 = st.columns([2, 1.5, 1.5, 1])
    with c1:
        ten_chon = st.selectbox("Chọn môn đã nhập", ds_ten)
        idx = ds_ten.index(ten_chon)
        mon_dang_chon = st.session_state.ds_mon[idx]
    with c2:
        gia_tri_mac_dinh = float(mon_dang_chon.diem_KTHP) if mon_dang_chon.diem_KTHP is not None else 8.0
        diem_kthp_moi = st.number_input("Điểm KTHP mới", min_value=0.0, max_value=10.0, value=gia_tri_mac_dinh, step=0.1)
    with c3:
        st.write("")
        st.write("")
        if st.button("Lưu điểm KTHP", use_container_width=True):
            mon_dang_chon.diem_KTHP = diem_kthp_moi
            st.rerun()
    with c4:
        st.write("")
        st.write("")
        if st.button("Xóa môn", use_container_width=True):
            st.session_state.ds_mon.pop(idx)
            st.rerun()

    st.divider()
    gpa = tinh_GPA(st.session_state.ds_mon)
    cpa = tinh_CPA(st.session_state.ds_mon, tin_cu, cpa_cu)

    m1, m2 = st.columns(2)
    m1.metric("GPA Học kỳ dự kiến", gpa)
    m2.metric("CPA Tích lũy mới", cpa)