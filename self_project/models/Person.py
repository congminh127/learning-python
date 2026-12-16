"""class Person:
    def __init__(self, full_name, DoB, gender):
        self.full_name = " ".join(full_name.split()).title():"""
'''Vì đây là lập trình hướng đối tượng(OOP), Person.py hướng đến đối tượng học sinh, lấy tên, DoB, năm học và học kì 
- Về OOP, nó là gì?
=> nó là lập trình lấy đối tượng(object) theo thuộc tính của tụi no, mỗi class (model) try cập vào 1 phần dữ liệu theo
thuộc tính đã lập trình trước(ví dụ như person.py chỉ lấy thuộc tính tên, DoB,năm học và kì và scoreboard sẽ lấy phần
điểm), tránh việc một kí hàm và một kí dữ liệu.
TẠI SAO ĐẺ RA CÁI NÀY???????
 -  Việc nó tạo ra để kiểm soát lượng thông tin được nhận từ hàm, tránh việc hàm sửa bậy sửa bạ trên file thông tin(Vd:
điểm toán: 15đ) và gom dữ liệu thành 1 cục nhìn rối hết cả con mắt
 - Tính tái sử dụng: cho phép các models con khác như score, student_id sử dụng lại 
 - Quy trình OOP: lấy đối tượng(object) theo lập trình -> xử lí qua các hàm(exc) -> lưu trũ(self) -> xuất(sử dụng)    
- Class Person chỉ cần lấy student_full_name, ngày sinh, và giới tính của từng người'''

class Person:
    #__init__ để lấy dữ liệu
    def __init__(self, student_full_name, DoB ,gender):
        # gắn self để lưu trữ trên bộ nhớ, ko có self là bay sạch
        # split= > tách một tên ra thành nhiều biến, rồi thành list => dùng join để nhập lại và title để viết hoa
        self.student_full_name = " ".join(student_full_name.split()).title()
        self.DoB = DoB
        self.gender = gender
    # v phần def __str__self():
    #à thì phần này chủ yếu để phục vụ test code thôi, nếu ko có thì nó in tọa độ trên RAM, không cần thiết lắm nếu như
    #đã kết nối hết lại rồi thì nó chỉ lấy mỗi thông tin phần def __init__(self):
    def __str__(self):
        return f"Tên:{self.student_full_name} - Ngày sinh:{self.DoB} - giới tính:{self.gender}"

    def to_dict(self):
        return {
            "student_full_name": self.student_full_name,
            "DoB": self.DoB,
            "gender": self.gender,
        }

    @classmethod
    def from_dict(cls, data):
        return cls(data["student_full_name"], data["DoB"], data["gender"])
