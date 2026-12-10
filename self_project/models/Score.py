'''Scoreboard model'''
"""Có hai quy tắc của tính chất kế thừa của OOP, 
 - IS - A: là một, student kế thừa từ person vì từng em học sinh là một con người
 - HAS - A: có một, Score.py không phải là một học sinh nên không kế thừa từ con
 người(Person.py) hay học sinh(student.py) mà là mỗi học sinh có 1 bảng điểm 
 (score.py) riêng.
 - Nếu như để Score.py kế thừa cả person.py và student.py thì cái đống ngày sinh, gender
 phải mang thêm một đống điểm.
 - Cách lựa chọn giữa hai cái này là đặt câu hỏi X là Y hay X có Y."""
"""class Score cần mã số học sinh,lớp nào, điểm, năm học, và kì"""
'''cai d c m'''


class Score:
    def __init__(self, score, school_year, semester, ):
        try:
            pass
        except ValueError:
            raise ValueError('Student number must be an integer')
            pass
        self.school_year = str(school_year).strip()
        self.semester = str(semester)
        # dict(dictionary): là danh sách. khác với list, dict lưu giá trị dưới dạng key:value, list chỉ lưu dưới dạng
        # danh sách đơn giản, rất dễ lệch dữ liệu, dict gần như khắc phục điều đó khi chỉ có 1 khóa gắn với 1 giá trị
        self.score = {}
        # mở danh sách rỗng
        if isinstance(score, dict) and len(score) > 0:
            # check nếu như score có trong dict, và độ dài(len) của biến lớn hơn 0
            for mon, diem in score.items():
                # từ mon(key) và điểm(value) lấy từ score(items lấy cả hai value và key):
                # đơn giản hóa dữ liệu môn (key)
                real_mon = str(mon).strip()
                # biến điểm thành str để thay , thành .
                real_diem_1 = str(diem).replace(',', '.')
                # đơn giản hóa dữ liệu điểm (value)
                # ở bước này, score là một cái dict chưa lọc chứa tất cả diem va mon
                try:
                    # ép điểm thành float
                    real_diem_2 = float(real_diem_1)
                except ValueError:
                    raise ValueError('Score must contain a float')
                    # ktra lỗi

                if 0 <= real_diem_2 <= 10:
                    self.score[real_mon] = real_diem_2
                    # cú pháp(Self).dict[key]=value
                    # ép key của dict vào value
                    # btw self để lữu trữ
                else:
                    raise ValueError('Score must be between 0 and 10')
                # kiểm tra tính chính xác của dữ liệu, đưa lỗi lên các tầng trên nếu có
        else:
            raise ValueError('điểm Không hợp lệ')
        # tương tự kiểm tra lỗi

    def calculate_gpa(self):
        """Tính điểm trung bình cộng các môn văn hóa, làm tròn 2 chữ số."""
        Tong = sum(self.score.values()) / len(self.score)
        return round(Tong, 2)

    def to_dict(self):
        return {




            "score": self.score,

            "school_year": self.school_year,

            "semester": self.semester
        }

    @classmethod
    def from_dict(cls, data):
        return cls(

            data["score"],
            data["school_year"],
            data["semester"]
        )


if __name__ == "__main__":
    # 1. Test dữ liệu hợp lệ
    raw_scores = {
        " Toán ": "8,5",
        "Văn": 7.5,
        "Anh": "9.0",
        "Lý": 8,
        "Hóa": 10,
        "Tin": 1,
        "Sinh": 3,
    }

    bang_diem = Score(

        score=raw_scores,
        school_year="2025-2026",
        semester="HK1"
    )


    print("Bảng điểm sạch:", bang_diem.score)
    print("GPA:", bang_diem.calculate_gpa())
# print("Xếp loại:", bang_diem.get_rank())
