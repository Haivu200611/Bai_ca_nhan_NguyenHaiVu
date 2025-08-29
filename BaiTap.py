import heapq

def tsp_nhanh_va_can(ma_tran_chi_phi, diem_bat_dau=0):
    n = len(ma_tran_chi_phi)
    chi_phi_nho_nhat = min(
        ma_tran_chi_phi[i][j]
        for i in range(n)
        for j in range(n)
        if i != j
    )

    def ham_can(duong_di, tong_chi_phi):
        return tong_chi_phi + (n - len(duong_di) + 1) * chi_phi_nho_nhat

    hang_doi = []
    chi_phi_tot_nhat = float('inf')
    hanh_trinh_tot_nhat = []

    heapq.heappush(hang_doi, (ham_can([diem_bat_dau], 0), 0, [diem_bat_dau], set([diem_bat_dau])))

    while hang_doi:
        can, tong_chi_phi, duong_di, da_di = heapq.heappop(hang_doi)

        if can >= chi_phi_tot_nhat:
            continue

        if len(duong_di) == n:
            chi_phi_quay_ve = ma_tran_chi_phi[duong_di[-1]][diem_bat_dau]
            tong = tong_chi_phi + chi_phi_quay_ve
            if tong < chi_phi_tot_nhat:
                chi_phi_tot_nhat = tong
                hanh_trinh_tot_nhat = duong_di + [diem_bat_dau]
            continue

        for thanh_pho in range(n):
            if thanh_pho not in da_di:
                chi_phi_di = ma_tran_chi_phi[duong_di[-1]][thanh_pho]
                moi_tong = tong_chi_phi + chi_phi_di
                moi_duong = duong_di + [thanh_pho]
                moi_da_di = da_di | {thanh_pho}
                moi_can = ham_can(moi_duong, moi_tong)

                if moi_can < chi_phi_tot_nhat:
                    heapq.heappush(hang_doi, (moi_can, moi_tong, moi_duong, moi_da_di))

    return {
        "chi_phi_tot_nhat": chi_phi_tot_nhat,
        "hanh_trinh": hanh_trinh_tot_nhat
    }

ma_tran_chi_phi = [
    [0, 3, 8, 5, 4],
    [4, 0, 2, 5, 9],
    [5, 10, 0, 7, 3],
    [2, 6, 8, 0, 5],
    [5, 7, 9, 3, 0]
]

ten_thanh_pho = ['A', 'B', 'C', 'D', 'E']

ket_qua = tsp_nhanh_va_can(ma_tran_chi_phi)

hanh_trinh_chu = [ten_thanh_pho[i] for i in ket_qua["hanh_trinh"]]

print("Chi phi tot nhat:", ket_qua["chi_phi_tot_nhat"])
print("Hanh trinh:", hanh_trinh_chu)
