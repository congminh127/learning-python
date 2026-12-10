"""Import class giao diện ở dây, từ thư mục"""
import sys
from pathlib import Path

from PyQt6.QtWidgets import QApplication, QMainWindow
from PyQt6.QtWidgets import QMessageBox

from Simple_login.UI.UEL_Login import Ui_MainWindow
from Simple_login.UI.chuyen_slide import BannerSlider

"""code mẫu ở đâu"""
class LoginWindow(QMainWindow, Ui_MainWindow):
    def __init__(self):
        super().__init__()
        # 1. Dựng toàn bộ nút bấm ở đây.
        self.setupUi(self)
        self.btnLogin.clicked.connect(self.xu_ly_dang_nhap)
        self.btnGoogleLogin.clicked.connect(self.close)
        
        # gắn self vào biến này để biến nó thành global và lưu trũ
        self.so_lan_sai = 0
        # Phải thụt lề nằm bên trong __init__ và nằm SAU self.setupUi(self)
        '''đoạn này Ai viết nha ae chứ thua'''
        BASE_DIR = Path(__file__).resolve().parent
        IMG_DIR = BASE_DIR / "img"

        ds_slide = [
            str(IMG_DIR / "bg_slide_1.jpg"),
            str(IMG_DIR / "bg_slide_2.jpg"),
            str(IMG_DIR / "bg_slide_3.jpg"),
        ]
        self.slider = BannerSlider(self.lblBannerBg, ds_slide, 5000)
        #Code xử lí đăng nhập
    def xu_ly_dang_nhap(self):
        so_lan_sai = 0
        #khai báo username và password
        Username = self.txtUsername.text()
        Password = self.txtPassword.text()
        #check giáo viên
        if Username == "toilagiaovien" and Password == "123" and self.chkRememberMe.isChecked():
            QMessageBox.information(self, "Đăng nhập thành công", "chào mừng giáo viên")
            #code mở màng hình giáo viên sẽ ở đây nha thk e
            pass
        #check học sinh
        elif Username =="toilamothocsinh" and Password =="123":
            QMessageBox.information(self, "Đăng nhập thành công", "chào mừng học sinh")
            #code mo hinh hoc sinh o day
            pass
        #kiểm 3 lần đăng nhập
        else:
            #conlai không cần gắn self vì chạy 1 lần là cút
            self.so_lan_sai = self.so_lan_sai + 1
            conlai = 3 - self.so_lan_sai
            if conlai > 0:
                QMessageBox.warning(self, "Sai tài khoản hoặc mật khẩu", f"Còn lại {conlai} lần thử nha thk e a")
            else:
                QMessageBox.critical(self, "thôi rồi em ơi", "thử lại lần sau em nhé")
                self.close()
"""khối này để khi import không bị dính vòng lặp, khối if chỉ chạy khi chạy file này, import sẽ ko chạy phần dưới"""
if __name__ == "__main__":
# 3. Khối lệnh bắt buộc để khởi chạy cửa sổ PyQt6
    app = QApplication(sys.argv)
    window = LoginWindow()
    window.show()
    sys.exit(app.exec())
print ("gay")