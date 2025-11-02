#import các chức năng và hàm cơ bản mà giao diện cần
import sys
from PyQt6 import QtWidgets
from PyQt6.QtWidgets import QApplication,QWidget
from giaodien import *
from xuli import *

#tạo lớp để điều khiển giao diện
class MainWindow():
    def __init__(self):   #tạo hàm để lấy giao diện từ giaodien.ui
        self.mainwin = QWidget()
        self.ui = Ui_Form()
        self.ui.setupUi(self.mainwin)
    def show(self):   #tạo hàm chạy giao diện trên cửa sổ
        self.mainwin.show()
    def lienketnutlenh(self):   #tạo hàm sử dụng nút lệnh tính và thoát
        self.ui.pbttinh.clicked.connect(self.xulinoibo)
        self.ui.pbtthoat.clicked.connect(QApplication.instance().quit)
    def xulinoibo(self):   #tạo hàm tính toán và phân tích có thể chạy trên giao diện
        try:   #tính và phân tích rồi in ra giao diện
            cao=self.ui.lnecc.text()   #nhập chiều cao từ bàn phím
            cao=int(cao)
            nang=self.ui.lnecn.text()   #nhập cân nặng từ bàn phím
            nang=int(nang)
            bmi = tinh(cao,nang)   #tính chỉ số bmi
            self.ui.lnekq.setText(str(bmi))   #in kết quả ra giao diện
            nx = phanloai(bmi)   #phân tích dựa trên chỉ số
            self.ui.lnenx.setText(nx)   #in nhận xét ra giao diện
        except ValueError:   #nhắc nhở với những trường hợp nhập không đúng số nguyên
            self.ui.lnekq.setText("Lỗi! Vui lòng nhập kiểu dữ liệu số nguyên.")

#bắt đầu chạy giao diện
if __name__ == "__main__":   #kiểm tra xem đang chạy trực tiếp ở file gốc hay là file khác đang import file gốc (trong trường hợp này thì bỏ dòng này đi vẫn có thể chạy bình thường)
    app = QApplication(sys.argv)
    window = MainWindow()
    window.lienketnutlenh()
    window.show()
    app.exec()