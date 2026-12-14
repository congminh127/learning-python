'''THƯ VIỆN NUMPY!'''
import numpy as np

print("NUMPY<!")
"""NumPy (Numerical Python) nôn na là thư viện nền tảng cho tính toán khoa học 
và xử lý dữ liệu số trong Python."""
""" I. ARRAY -----> MẢNG !"""
print(f"{'I.ARRAY':<10}")
# chính xác hơn thì array là chương I: MATRICS của TKT.
# khác với list thì array không có dấu , ngăn cách.
# và btw thì nó là định dạng khác hoàn toàn:
#          <class 'numpy.ndarray'>
score = np.array(
    [[5, 7, 8, 2],  # =====> ma trận
     [8, 5, 9, 3]])
print(score)
print("score + 9 =", score + 9)
print("lọc những thằng cu từ 5:", score[score >= 5])
"""II.Các đặt trưng của bảng"""
print(f"{'II.Các đặt trưng của toán tử':<10}")
print("tổng của bảng:", np.sum(score))
print("trung bình của bảng:", np.mean(score))  # 5.TKT
print("Trung vị của bẳng:", np.median(score))
print("Độ lệch chuẩn:", np.std(score))
print("max/min của bảng", np.max(score), "/", np.min(score))
""" III. Phân loại"""
print(f"{'III.Phân loại':<10}")
tren_8 = np.sum([score >= 8])
# trả về các phần tử true = 1, false = 0
# tránh nhầm với np.sum(score[score] >=8
# là cộng hết các phaanf tử trên 8 lại với nhau!
print("số lượng phần tử trên 8:",tren_8)
# np.select 1: thực chất phần này là một if/elif(condlist) và tùy theo đó
# trả về (choicelist) tương ứng.
# default = else.
dieu_kien = [
    score >= 8,
    score >=7,
    score >=5
]
choice = ["yes", "no", "oc cac"]
print("select:",np.select(dieu_kien, choice, default = "ngu"))
# np. select 2: sẽ tùy vào mức độ mà cộng
bonus_scores = np.select(
    [score >= 8.0, score >= 5.0],
    [score, score + 0.5],
    default=score + 1.0
)
print("+ điểm:",bonus_scores)
"""IV. Phù thủy numpy."""
print("VI. Phù thủy numpy.")
ky_hoc = np.array([1, 2, 3])
dtb_3_ky = np.array([7.2, 7.8, 8.3])

he_so_goc, he_so_chan = np.polyfit(ky_hoc, dtb_3_ky, 1)  # Hồi quy tuyến tính bậc 1 (y = ax + b)
du_bao_ky_4 = round(he_so_goc * 4 + he_so_chan, 2)
print("Dự báo ĐTB kỳ 4:", du_bao_ky_4)  # -> ~8.87 (xu hướng tăng vì he_so_goc > 0)