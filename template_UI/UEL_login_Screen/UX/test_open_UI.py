import sys
from PyQt6.QtWidgets import QApplication, QMainWindow
from template_UI.UEL_login_Screen.UI.UEL_Login import Ui_MainWindow  # Import class giao diện từ thư mục UI


class LoginWindow(QMainWindow, Ui_MainWindow):
    def __init__(self):
        super().__init__()
        # 1. Dựng toàn bộ nút bấm, ô nhập liệu từ file UEL_Login.py lên cửa sổ
        self.setupUi(self)

        # 2. Gắn sự kiện click cho nút bấm (đổi 'btnLogin' thành đúng objectName bạn đặt)
        # self.btnLogin.clicked.connect(self.xu_ly_dang_nhap)

    def xu_ly_dang_nhap(self):
        # Code kiểm tra tài khoản / mở màn hình chính sẽ viết ở đây
        pass


# 3. Khối lệnh bắt buộc để khởi chạy cửa sổ PyQt6
if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = LoginWindow()
    window.show()
    sys.exit(app.exec())