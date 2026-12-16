"""học hàm đệ quy"""

import math

"""I. Khái niệm. """
# Đệ quy gồm hai phần:
# 1: Điểm dừng: là điều kiện để vòng lăp dừng lại, nếu không có thì s văng lỗi:
#               RecursionError: maximum recursion depth exceeded
# 2: Điểm lặp: cho dần về cuối
# các bước tư duy là:
# 1: Làm sao để kết thúc vòng lặp?
# 2: Làm sao để bài toán giảm đi một nấc
# 3: Niềm tin để nó thật sự hoạt động
"""II.thực"""
"""300 bài đệ quy cơ bản"""


# ví dụ 1:
def dem_nguoc(n):  # cho đếm ngược từ số n về 0:
    # 1. Điểm dừng nếu n == 0:
    if n == 0:
        print("hết rồi bro")
        return
    print(n)
    # 2. gọi lại chính nó nhưng biến lần này là n - 1
    dem_nguoc(n - 1)


print(dem_nguoc(3))


# ví dụ 2:
def dao_chuoi(s: str) -> str:
    # 1. Điểm dừng (Base case): chuỗi rỗng hoặc còn 1 ký tự thì khỏi đảo nữa
    if len(s) <= 1:
        return s

    # 2. Bước đệ quy: bốc chữ cái đầu tiên (s[0]) đẩy ra sau cùng, phần đuôi (s[1:]) xử lý tiếp
    return dao_chuoi(s[1:]) + s[0]
    ### Ví dụ đoạn này là chữ p bóc ra cuối rồi để ython để đoạn sau xử lí tiếp
    ### = > ythonp


print(dao_chuoi("python"))  # -> "nohtyp"


# ví dụ 3:
def tong(n):
    if n == 1:
        return 1
    return n + tong(n - 1)


print(tong(3))


# ví dụ 4: Luy thua (x, n)
def luy_thua(x, n):
    if n == 0:
        return 1
    return x * luy_thua(x, n - 1)


print(luy_thua(5, 0))


# ví dụ 5: Tổng các chữ số đã cho
def tong_chu_so(n):
    if n < 10:
        return n
    digit = n % 10  # phép chia lấy phần dư! nghĩa là nếu 1234 thì chia 10 dư 4
    n = n // 10  # trừ 1 đi số đã lấy
    return tong_chu_so(n) + digit


print(tong_chu_so(1234))

# ví dụ 6: kiểm tra đối xứng:


def la_doi_xung(s) -> bool:
    if len(s) <= 1:
        return True
    if s[0] != s[-1]:
        return False
    return la_doi_xung(s[1:-1])


print(la_doi_xung("AAIAA"))

# ví dụ 7: đếm chữ số


def dem_chu_so(n):
    if n < 10:
        return 1
    n = n // 10
    return 1 + dem_chu_so(n)


# ví dụ 8: số lớn nhất trong n


def max_chu_so(n):
    if n < 10:
        return n
    digit = n % 10
    return max(digit, max_chu_so(n // 10))


# ví dụ 9: tổng phân số:


def tong_phan_so(n):
    if n == 1:
        return n
    digit = 1 / n
    return digit + tong_phan_so(n - 1)


# ví dụ 10: căn lòng nhau!
def can_long_nhau(n):
    if n == 1:
        return math.sqrt(2)
    return math.sqrt(2 + can_long_nhau(n - 1))


# ví dụ 11: ucln
def ucln(a, b):
    if b == 0:
        return a
    return ucln(b, a % b)


##### 2. đệ quy + list! #####
# kĩ thuật slicing list !
# = > ds[0] = > lấy phần tử đầu tiên !
# = > ds[1:]= > cắt thk cu đầu tiên, lấy tất cả bọn còn lại, tương tự n
# = > ds[:1] = ds[0]
# ĐỐI VỚI LIst trong đệ quy:
# Ví dụ: [4, 9, 2, 7] → Đầu 4, Đuôi [9, 2, 7] → [2, 7] → [7] → [] ===== ds[1:]
# vậy thì nguyên tắc cốt lõi là xử lí giá trị đầu(ds[0]) => rồi để ĐQ làm vc
# còn lại: len == 0 cho bài cộng
# len <= 1 Dùng cho bài so sánh (như tim_max — không thể trả 0 khi rỗng vì lỡ list toàn số âm [-5, -2, -9]; hoặc la_tang_dan vì cần ít nhất 2 phần tử mới so được ds[0] với ds[1]).
# ví dụ 12:
def tich_list(ds: list[int | float]) -> int | float:  # ( này key )
    if len(ds) == 0:
        return 1
    return ds[0] * tich_list(ds[1:])

def dao_list(ds: list[int | float]):  # ( này key )
    if len(ds) == 0:
        return []
    return dao_list(ds[1:]) + [ds[0]]