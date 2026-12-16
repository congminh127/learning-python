'''set · tuple · lambda · sorted()'''
import numpy as np

print("set · tuple · lambda · sorted()")
"""I.SET"""
'''1.Cơ bản'''
print("1.")
# s = {1 , 5 , 3} vẫn là set vì khi này ko gắn key: value
# set dng ngoac nhon giong dict, nhung lai khong co key: value.
# set chỉ nhận dữ liệu cơ bản như str, float, int,...
ds_lop = [str("12A6"), "12A6", "12A6", "12A8", "12A6", "12A7"]
print(set(ds_lop))  # đóng gói
# dùng cho trường hợp muốn gom lại những d/liệu lặp lại với nhau.
print("2.")
print("khởi tạo set", set("wakanda!"))
# nếu viết s={} => thì PY sẽ hiểu nhầm là dict.
'''3. Thao tác cơ bản.'''
# 1. Tạo set & tự lọc trùng
diem = {8, 9, 8, 7, 9, 10}
# {8, 9, 10, 7} (mất các số trùng, thứ tự in ra ngẫu nhiên)
print("bảng điểm gốc:", diem)
# 2. Thêm và xóa
diem.add(6)  # Thêm số 6 -> {6, 7, 8, 9, 10}
diem.discard(7)  # Xóa số 7 -> {6, 8, 9, 10}
# KHUYÊN DÙNG DISCARD HƠN VÌ REMOVE CÓ THỂ SẼ LỖI KHI KH CÓ PHẦN TỬ
# DISCARD THÌ CÓ THÌ XÓA KH CÓ TH THÔI
# 3. Kiểm tra & đếm
print(2 in diem)  # false
print("số lượng điểm:", len(diem))  # 4
print("điểm sau", diem)

# 4. Duyệt từng phần tử
for d in diem:
    print("điểm mười:", "True" if d >= 10 else "False")
# 5 GIAO / HỢP / HIỆU
gioi_toan = {"Minh", "Bảo", "Diệu", "Thành"}
gioi_van = {"Minh", "My", "Như"}
print(gioi_toan)
print(gioi_van)
print("Giỏi CẢ Toán LẪN Văn (Giao &):", gioi_toan & gioi_van)
# -> {'Minh'}
print("Giỏi Toán HOẶC Văn (Hợp |):", gioi_toan | gioi_van)
# -> 6 bạn không trùng
print("Chỉ giỏi Toán, ko giỏi Văn (-):", gioi_toan - gioi_van)
# -> {'Bảo', 'Diệu', 'Thành'}
"""II. TUPLE!"""
# thực chất tuple là một cái list, NHƯNg nó không bị sửa đổi qua append, discard hay remove.
# list: t = []
# tuple: t = ()
t = [10, 11, 12]
b = (10, 11, 12)
print("list:", t)
print("tuple:", b)
# 1. Khởi tạo tuple
toa_do = (10.5, 20.8)
ngay_trong_tuan = "T2", "T3", "T4"  # Không cần ngoặc vẫn là tuple

# 2. Bẫy 1 phần tử
a = (5)  # <class 'int'>   -> chỉ là số 5
b = (5,)  # <class 'tuple'> -> mới là tuple 1 phần tử

# 3. Truy xuất như list nhưng cấm sửa
print(toa_do[0])  # 10.5


# toa_do[0] = 99.9     # Lỗi TypeError: 'tuple' object does not support item assignment
# thử nhẹ cái hàm.
def rank(dtb):
    if dtb > 9:
        rank = " Xs "
    elif dtb > 8:
        rank = " G "
    elif dtb > 7:
        rank = " K "
    elif dtb > 5:
        rank = "gà "
    else:
        rank = " ngu        "
    return round(dtb, 2), rank.strip()


print(rank(8.512))  # = > (8.51, 'G'), dạng tuple
"""III. Lambda"""


# Nó là một cái hàm.
# Cách truyền thống:
def tinh_dtb_nhanh(toan, van):
    return (toan + van) / 2


# Cách viết Lambda tương đương:
tinh_dtb_lambda = lambda toan, van: (toan + van) / 2

print(tinh_dtb_lambda(8.0, 9.0))  # -> 8.5
"""IV. Sorted """
# xếp hạng đa tiêu chí
# Độc lập và khác hoàn toàn với sort
# sort chỉ dùng cho list vì nó thay đổi các giá trị
# còn sorted dùng cho mọi loại biến.
# 1. Sắp xếp list các tuple (Tên, Điểm) theo điểm giảm dần
ds_tuple = [("Minh", 8.5), ("An", 9.2), ("Bảo", 7.0), ("Diệu", 8.5)]
# x ở đây là từng tuple ('Minh', 8.5) -> x[1] là điểm số
top_diem = sorted(ds_tuple, key=lambda x: x[1], reverse=True)
print(top_diem)
# [('An', 9.2), ('Minh', 8.5), ('Diệu', 8.5), ('Bảo', 7.0)]

# 2. Sắp xếp list các dict theo key "dtb" tăng dần
ds_dict = [
    {"ten": "Minh", "dtb": 8.5},
    {"ten": "An", "dtb": 9.2},
    {"ten": "Bảo", "dtb": 7.0}
]
xep_tang = sorted(ds_dict, key=lambda sv: sv["dtb"])

# 3. Sắp xếp nhiều tiêu chí (Phá thế hòa bằng tuple)
# Yêu cầu: Điểm cao xếp trước; nếu bằng điểm thì xếp tên theo thứ tự A -> Z
# Mẹo: Trả về tuple (-điểm, tên) -> dấu trừ đảo chiều số, còn chuỗi giữ nguyên A-Z
chuan_hoa = sorted(ds_tuple, key=lambda x: (-x[1], x[0]))
print(chuan_hoa)
# [('An', 9.2), ('Diệu', 8.5), ('Minh', 8.5), ('Bảo', 7.0)] ('Diệu' lên trước 'Minh')
print("ng")