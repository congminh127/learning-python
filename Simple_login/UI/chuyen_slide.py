from PyQt6.QtCore import QTimer
from PyQt6.QtGui import QPixmap


class BannerSlider:
    def __init__(self, target_label, ds_anh, thoi_gian_ms=5000):
        self.label = target_label
        self.ds_anh = ds_anh
        self.index = 0

        # Gắn QTimer theo target_label để Qt tự dọn dẹp khi đóng cửa sổ
        self.timer = QTimer(target_label)
        self.timer.timeout.connect(self.chuyen_slide)
        self.timer.start(thoi_gian_ms)

    def chuyen_slide(self):
        if not self.ds_anh:
            return
        self.index = (self.index + 1) % len(self.ds_anh)
        self.label.setPixmap(QPixmap(self.ds_anh[self.index]))