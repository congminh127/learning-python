import numpy as np
import pandas as pd

MON_HOC = ("toan", "ly", "hoa", "sinh", "tin", "van", "su", "anh")


class GradeService:

    @staticmethod
    def classify_rank(gpa: float) -> tuple[float, str]:
        # Làm tròn gpa 2 chữ số
        gpa = round(gpa, 2)
        # Xét >= 9.0 Xuất sắc, >= 8.0 Giỏi, >= 6.5 Khá, >= 5.0 Trung bình, còn lại Yếu
        if gpa >= 9:
            rank = "Xuất sắc"
        elif gpa >= 8:
            rank = "Giỏi"
        elif gpa >= 6.5:
            rank = "Khá"
        else:
            rank = "Yếu"
        return (gpa, rank)

        # Trả về tuple (gpa_tron, hoc_luc)

    @staticmethod
    def get_available_filters(students) -> dict:  # lấy danh sách các lựa chọn có sẵn để đổ vào 2 cái menu
        # Tạo 2 set rỗng: classes = set(), terms = set()
        classes = set()
        terms = set()
        # Duyệt từng student -> add class_name vào classes
        for student in students:
            classes.add(student.class_name)
            for sc in student.scores:
                #   Duyệt từng sc trong student.scores -> add (sc.school_year, sc.semester) vào terms
                terms.add((sc.school_year, sc.semester))
        # Trả về dict gồm list đã sorted của classes và terms
        return {"classes": sorted(classes), "terms": sorted(terms)}
        pass

    @staticmethod
    def to_dataframe(students, semester: str, school_year: str, class_name=None) -> pd.DataFrame:
        # Chuẩn hóa semester, school_year
        semester = semester.upper().strip()
        school_year = school_year.upper().strip()
        # Tạo list rows = []
        rows = []
        # Duyệt từng student:
        for student in students:
            #   Nếu có lọc class_name và student.class_name != class_name -> continue
            if class_name is not None and student.class_name != class_name:
                continue
            #   Tìm trong student.scores bản điểm khớp semester & school_year:
            for sc in student.scores:
                if(sc.school_year.upper().strip() == school_year) and (sc.semester.upper().strip() == semester):
                    gpa, rank = GradeService.classify_rank(sc.calculate_gpa())
                    #     Nếu có -> tính gpa, rank = GradeService.classify_rank(sc.calculate_gpa())
                    rows.append({ #      -> append vào rows
                        "student_full_name": student.student_full_name,
                        "student_id": student.student_id,

                        "class_name": student.class_name,
                        **sc.score,
                        "dtb": gpa,
                        "hoc_luc": rank
                    })
                    break
        return pd.DataFrame(rows)

    @staticmethod
    def get_top_students(students, semester: str, school_year: str, top_n: int = 10, min_gpa: float = 8.0) -> list[
        dict]:
        # Gọi to_dataframe(...)
        df = GradeService.to_dataframe(students, semester, school_year)
        if df.empty:
            return [] # Nếu df rỗng -> trả về []

        # Chuyển sang list[dict] (hoặc lọc điều kiện df["dtb"] >= min_gpa trước)
        # Với mỗi bạn, tìm môn điểm cao nhất (thế mạnh) từ 8 mônsc.semester
        # Dùng sorted(..., key=lambda x: (-x["dtb"], -x["toan"], x["ho_ten"]))
        # Cắt [:top_n] và trả về
        pass

    @staticmethod
    def get_class_kpi(students, semester: str, school_year: str, class_name=None) -> dict | None:
        # Gọi to_dataframe(...)
        # Nếu df rỗng -> return None
        # Rút cột "dtb" sang numpy array -> tính mean, median, std, min, max (làm tròn 2 số)
        # Rút ma trận 8 môn (44 x 8) sang numpy -> np.nanmean(..., axis=0) để ra dict ĐTB 8 môn
        # Đếm số lượng từng loại học lực (Xuất sắc, Giỏi, Khá, TB, Yếu)
        # Trả về dict tổng hợp
        pass

    @staticmethod
    def compare_student_with_class(students, student_id: str, semester: str, school_year: str) -> list[dict] | None:
        # Gọi to_dataframe(...) -> nếu rỗng return None
        # Tìm dòng có ma_hs == student_id -> không thấy thì return None
        # Tính ĐTB 8 môn của cả lớp
        # Duyệt từng môn trong SUBJECT_KEYS:
        #   chenh_lech = round(diem_hs - dtb_lop, 2)
        #   gom {"mon": ..., "diem_hs": ..., "dtb_lop": ..., "chenh_lech": ...}
        # Trả về list 8 dict
        pass

    @staticmethod
    def get_subject_correlation(students, semester: str, school_year: str):
        # Gọi to_dataframe(...)
        # Nếu len(df) < 2 -> return None, None
        # corr_df = df[list(SUBJECT_KEYS)].corr().round(2)
        # Duyệt 2 vòng for (i < j) để không so môn với chính nó và không trùng cặp (Toán-Lý vs Lý-Toán)
        # Tìm cặp có trị tuyệt đối tương quan cao nhất
        # Trả về tuple (corr_df, strongest_pair)
        pass

    @staticmethod
    def predict_next_term(student) -> dict | None:
        # Sắp xếp student.scores theo (sc.school_year, sc.semester) bằng sorted + lambda
        # Nếu số kỳ < 2 -> return None (chưa đủ dữ liệu dự báo)
        # Tạo mảng x = np.arange(1, len(scores) + 1) và y = np.array([sc.calculate_gpa() ...])
        # Dùng np.polyfit(x, y, 1) -> lấy he_so_goc, he_so_chan
        # Tính dự báo cho kỳ tiếp theo (kẹp trong khoảng [0.0, 10.0] bằng np.clip!)
        # Xác định xu hướng (he_so_goc > 0.1 -> "Tăng", < -0.1 -> "Giảm", else "Ổn định")
        # Trả về dict kết quả
        pass
