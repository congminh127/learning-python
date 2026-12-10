from pathlib import Path
from self_project.models.Account import Account
from self_project.models.Score import Score

from self_project.storage.json_factory import JsonFactory
from self_project.models.Student import Student


class DataConnector:
    base_path = Path(__file__).parent.parent

    # hàm lấy dữ liệu ( từ json ):
    def __init__(self):
        # gán địa chỉ cho hai cái json
        self.account_path = self.base_path / "dataset" / "accounts.json"
        self.student_score_path = self.base_path / "dataset" / "student_score.json"
        # Nạp toàn bộ dữ liệu từ file JSON lên RAM ngay khi khởi tạo qua READ_json
        self.accounts = JsonFactory.read_json(self.account_path, Account)
        self.students = JsonFactory.read_json(self.student_score_path, Student)

    # hàm login
    def login(self, username, password):

        # Băm mật khẩu người dùng vừa gõ thành chuỗi SHA-256 để đối chiếu
        hashed_pw = Account.hash_password(password)

        for acc in self.accounts:
            if acc.username == username and acc.password_hash == hashed_pw:
                # Khớp tài khoản -> trả về nguyên object Account (để UI biết role là admin hay student)
                return acc

        # Duyệt hết danh sách không thấy -> sai tài khoản hoặc mật khẩu
        return None

    # NGHIỆP VỤ CRUD NHA ĂE

    # module 1: tìm kiếm học sinh

    def search_student(self, keyword):
        # 1 tạo danh sách rỗng
        results = []
        # 2 khởi tạo key word
        kw = str(keyword).strip().lower()
        # 3 Nếu như kw rỗng thì trả full danh sách
        if kw == "":
            return self.students
        else:
            # 4 nếu như kw có trong(in) các kí tự thì trả về các kết quả tuowng ứng
            for item in self.students:
                if (
                        kw in str(item.student_id).lower()
                        or kw in str(item.student_number).lower()
                        or kw in str(item.student_full_name).lower()
                        or kw in str(item.class_name).lower()
                ):
                    results.append(item)
        return results

    # module 2: thêm thằng ku mới.

    def add_new_student(self, new_student):
        # 1 khởi tạo id của học sinh mới
        new_student_id = str(new_student.student_id).strip()  # 2 ép biến
        # 3 kiểm tra xem nếu đã có id này rôồi
        for student in self.students:
            if str(student.student_id).strip() == new_student_id:
                return False
        # 4 đưa lên self
        self.students.append(new_student)
        # 5 để thk ku JSonFactory viết vào Json
        JsonFactory.write_json(self.student_score_path, self.students)
        return True

    # module 3: thêm điểm (phần này khác update score và là bổ trợ cho add student)
    # nếu đã có học sinh mói rồi thì phải add điểm cho nó
    def add_score(self, student_id, student_score):
        # 1 gọt ngay cái student_id
        clean_id = str(student_id).strip()
        # 2 kiểm tra thử có học sinh khớp student_id không
        for student in self.students:
            # 3 Nếu có:
            if str(student.student_id).strip() == clean_id:
                # 4 Kiểm tra nếu có bảng điểm kì này rồi
                # ( không phải sửa điểm nhẻ nên nếu có rồi thi qua module 4 sửa điểm )

                for sc in student.scores:
                    if (
                            sc.semester.strip().upper() == student_score.semester.strip().upper()
                            and
                            sc.school_year.strip() == student_score.school_year.strip()
                    ):
                        # 5 rồi thì thôi
                        return False
                # 5 CHưa có thì thêm nhẹ thằng em vào
                student.scores.append(student_score)
                JsonFactory.write_json(self.student_score_path, self.students)
                return True
        # 7 hmmm không có học sinh í
        return False

    # modulde 4: sửa điểm cho mấy thằng em(này key)
    def update_score(self, student_id, semester, school_year, subject, new_score):
        # 1 gọt mấy thk e biến cái
        clean_id = str(student_id).strip()
        clean_sem = str(semester).strip().upper()
        clean_year = str(school_year).strip()
        clean_subject = str(subject).strip()
        # 2 kiểm tra tính hợp leej của thk e New_score
        try:
            new_score = float(new_score)
            if new_score < 0.0 or new_score > 10.0:
                return False
        except ValueError:
            return False
        # 3 vòng kiểm tra
        for student in self.students: # chạy hết student trong students.py
            if str(student.student_id).strip() == clean_id: # Kiểm tra nếu khớp id
                #4 Khớp thi:
                for sc in student.scores:   # chạy từ score trong score.py
                    if (
                            sc.semester.strip().upper() == clean_sem
                            and
                            sc.school_year.strip() == clean_year
                    ): # kì học và năm học hợp lệ (đã co bản điểm)
                        if clean_subject in sc.score: # Nếu như đã có điểm môn hc đó.
                            sc.score[clean_subject] = new_score
                            # cú pháp(Self).dict[key]=value
                            # ép key của dict vào value
                            # kh đc viết ngược lại nha ku, viết nguwocj lại là phép gán
                            JsonFactory.write_json(self.student_score_path, self.students)
                            return True
        return False
    # module 5: Bay màu
    def delete_student(self, student_id):
        # 1 lại gọt dcm
        clean_id = str(student_id).strip()
        # 2 kiểm tra
        for student in self.students:
            # Nếu có:
            if str(student.student_id).strip() == clean_id:
                self.students.remove(student)
                #ngược lại với append, remove là xóa cái phần từ đó ra khỏi bộ nhớ
                JsonFactory.write_json(self.student_score_path, self.students)
                # kêu thk e jsonFactory làm nhiệm vụ
                return True
        return False




# test nhe
if __name__ == "__main__":
    dc = DataConnector()

    # 1. Đúc lại 2 tài khoản với mật khẩu đã băm SHA-256
    acc1 = Account("giao vien",
                   Account.hash_password("123"),
                   "teacher")
    acc2 = Account("Nguyễn Công Minh",
                   Account.hash_password("123"),
                   "student")
    acc2.student_id = "07032008"
    JsonFactory.write_json(dc.account_path, [acc1, acc2])

    # 2. Nạp lại dữ liệu mới từ file lên RAM và test đăng nhập

    for username, pw in [("giao vien", "123"), ("Nguyễn Công Minh", "123")]:
        user = dc.login(username, pw)
        if user:
            print("Đăng nhập thành công:",
                  user.username, "| Quyền:",
                  user.role)
        else:
            print("Sai tài khoản hoặc mật khẩu!")
        # 3 test mấy cái module
        # 3.1 test tìm kiếm
        for kw in ["Minh",
                   "07032008",
                   "12A6",
                   "22",
                   "KhongTonTai"]:
            ket_qua = dc.search_student(kw)
            print(f"\nTừ khóa '{kw}' -> {len(ket_qua)} kết quả:")
            for st in ket_qua:
                print("  ", st)
                for sc in st.scores:
                    print(f"     -> Kỳ {sc.semester} "
                          f"({sc.school_year}): "
                          f"{sc.score}")
        # 3.2 test thêm học sinh mới
    New_student = (Student
                   ("Nguyễn Công Test",
                          "K264111426",
                          "01/01/2008",
                          "Nam",
                          12,
                          "12A6"
                          ))

    print(dc.add_new_student(New_student))
    # 3.3 Test thêm bảng điểm
    diem_hk1 = Score(
        score={"toan": 9.0, "vat_li": 8.5, "tin_hoc": 9.5},
        school_year="2025-2026",
        semester="HK01"
    )

    print("Thêm điểm lần 1:", dc.add_score("K264111426", diem_hk1))
    # 3.4 sửa điểm
    print("sửa điểm K264111426:",
          dc.update_score("K264111426",
                          "HK01",
                          "2025-2026",
                          "toan",
                          10.0)
          )
    print(dc.delete_student("K264111426")
          )