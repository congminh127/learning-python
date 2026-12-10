""" Student Model """
'''đây là lúc tính kế thừa của OOP phát huy, cho phép các hàm con(Student) sử dụng thông tin của hàm cha(person.py).'''
# khai báo nhé.
''' class Student cần tên từng em, số của học sinh, ngày sinh, giới tính và lớp'''

# kế thừa(IS - A)từ Person thiều chiều dọc
from self_project.models.Person import Person
# kế thừa(HAS - A) từ Score theo chiều ngang, nghĩa là mỗi hc sinh có nhiều {SCORE}
from self_project.models.Score import Score


class Student(Person):

    def __init__(self, student_full_name, student_id, DoB, gender, student_number, class_name, scores=None):
        super().__init__(student_full_name, DoB, gender)
        self.student_id = str(student_id).strip()
        self.class_name = str(class_name).strip()

        self.scores = scores if scores is not None else []

    # TRY để tránh crash, int là để ép student_number thành số
        try:
            self.student_number = int(student_number)
        except ValueError:
            raise ValueError(f"Số thứ tự '{student_number}' không hợp lệ, phải là số nguyên!")


    def to_dict(self):
        return {
            "student_full_name": self.student_full_name,
            "student_id": self.student_id,
            "DoB": self.DoB,
            "gender": self.gender,
            "student_number": self.student_number,
            "class_name": self.class_name,
            "scores": [s.to_dict() for s in self.scores]
        }


    @classmethod
    def from_dict(cls, data):
        raw_scores = data.get("scores", [])
        score_objs = [Score.from_dict(item) for item in raw_scores]
        return cls(
            student_full_name=data.get("student_full_name", ""),
            student_id=data.get("student_id", ""),
            DoB=data.get("DoB", ""),
            gender=data.get("gender", "Chưa rõ"),
            student_number=data.get("student_number", 0),
            class_name=data.get("class_name", ""),
            scores=score_objs
        )
