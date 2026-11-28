class Mon_hoc:
    def __init__(self, ten_mon_hoc, so_tin_chi, he_so_diem_thanh_phan, diem_tx1, diem_tx2, trong_so_diem_tong_ket, tinh_GPA = True, diem_KTHP = None):
        self.ten_mon_hoc = ten_mon_hoc
        self.so_tin_chi = so_tin_chi
        self.he_so_diem_thanh_phan = he_so_diem_thanh_phan
        self.diem_tx1 = diem_tx1
        self.diem_tx2 = diem_tx2
        self.trong_so_diem_tong_ket = trong_so_diem_tong_ket
        self.tinh_GPA = tinh_GPA
        self.diem_KTHP = diem_KTHP

    def tinh_diem_trung_binh(self):
        diem_trung_binh = (self.diem_tx1 * self.he_so_diem_thanh_phan[0] + self.diem_tx2 * self.he_so_diem_thanh_phan[1]) / sum(self.he_so_diem_thanh_phan)
        return diem_trung_binh
    
    def can_bao_nhieu_diem_KTHP(self):
        diem_A = round((8.5 - self.tinh_diem_trung_binh()*(1-self.trong_so_diem_tong_ket)) / self.trong_so_diem_tong_ket, 2)
        diem_B_plus = round((7.7 - self.tinh_diem_trung_binh()*(1-self.trong_so_diem_tong_ket)) / self.trong_so_diem_tong_ket, 2)
        diem_B = round((7.0 - self.tinh_diem_trung_binh()*(1-self.trong_so_diem_tong_ket)) / self.trong_so_diem_tong_ket, 2)
        diem_C_plus = round((6.2 - self.tinh_diem_trung_binh()*(1-self.trong_so_diem_tong_ket)) / self.trong_so_diem_tong_ket, 2)
        diem_C = round((5.5 - self.tinh_diem_trung_binh()*(1-self.trong_so_diem_tong_ket)) / self.trong_so_diem_tong_ket, 2)
        diem_D_plus = round((4.7 - self.tinh_diem_trung_binh()*(1-self.trong_so_diem_tong_ket)) / self.trong_so_diem_tong_ket, 2)
        diem_D = round((4.0 - self.tinh_diem_trung_binh()*(1-self.trong_so_diem_tong_ket)) / self.trong_so_diem_tong_ket, 2)
        return {"A": diem_A, "B+": diem_B_plus, "B": diem_B, "C+": diem_C_plus, "C": diem_C, "D+": diem_D_plus, "D": diem_D}
    
    def quy_doi_he_4(self, diem_tong_ket):
        if diem_tong_ket >= 8.5:
            return "A", 4.0
        elif diem_tong_ket >= 7.7:
            return "B+", 3.5
        elif diem_tong_ket >= 7.0:
            return "B", 3.0
        elif diem_tong_ket >= 6.2:
            return "C+", 2.5
        elif diem_tong_ket >= 5.5:
            return "C", 2.0
        elif diem_tong_ket >= 4.7:
            return "D+", 1.5
        elif diem_tong_ket >= 4.0:
            return "D", 1.0
        else:
            return "F", 0.0
        
    def diem_tong_ket(self):
        if self.diem_KTHP is not None:
            diem_tong_ket = self.tinh_diem_trung_binh() * (1 - self.trong_so_diem_tong_ket) + self.diem_KTHP * self.trong_so_diem_tong_ket
            diem_chu, diem_he_4 = self.quy_doi_he_4(round(diem_tong_ket, 1))
            return {"he_10": round(diem_tong_ket, 1), "chu": diem_chu, "he_4": diem_he_4}
        else:
            return None
        
def tinh_GPA(mon_hoc_list):
    tong_diem_he_4 = 0
    tong_tin_chi = 0
    
    for mon_hoc in mon_hoc_list:
        if mon_hoc.tinh_GPA and mon_hoc.diem_KTHP is not None:
            diem_tong_ket = mon_hoc.diem_tong_ket()
            diem_he_4 = diem_tong_ket["he_4"]
            tong_diem_he_4 += diem_he_4 * mon_hoc.so_tin_chi
            tong_tin_chi += mon_hoc.so_tin_chi

    if tong_tin_chi == 0:
        return 0
    else:
        GPA = round(tong_diem_he_4 / tong_tin_chi, 2)
        return GPA
    
def tinh_CPA(mon_hoc_list, tin_tich_luy_cu=0, cpa_cu=0.0):

    tong_diem_he_4 = tin_tich_luy_cu * cpa_cu
    tong_tin_chi = tin_tich_luy_cu

    for mon_hoc in mon_hoc_list:
        if mon_hoc.tinh_GPA and mon_hoc.diem_KTHP is not None:
            diem_tong_ket = mon_hoc.diem_tong_ket()
            diem_he_4 = diem_tong_ket["he_4"]
            tong_diem_he_4 += diem_he_4 * mon_hoc.so_tin_chi
            tong_tin_chi += mon_hoc.so_tin_chi

    if tong_tin_chi == 0:
        return 0
    return round(tong_diem_he_4 / tong_tin_chi, 2)