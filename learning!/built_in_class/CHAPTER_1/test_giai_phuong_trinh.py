from giai_phuong_trinh import giai_phuong_trinh

try:
    a = float(input("nhap:"))
    b = float(input("nhap:"))
except ValueError:
    print("nhap error")

result = giai_phuong_trinh(a, b)
print("ket qua:", result)
