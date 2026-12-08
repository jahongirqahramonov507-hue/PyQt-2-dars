
from PyQt5.QtWidgets import QApplication, QWidget, QLabel,QGridLayout, QLineEdit, QPushButton, QVBoxLayout, QHBoxLayout
from PyQt5.QtCore import Qt  


# Qgridlayoutni, sender , backspace va  eval ni chatbotdan o'rganib olib keyin ishlatdim


class MyWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setStyleSheet("font-size:25px")

        self.main_lay=QGridLayout()

        self.edit_lane=QLineEdit()
        
        self.edit_lane.setAlignment(Qt.AlignRight)
        self.edit_lane.setReadOnly(True)

        self.v_main_lay=QVBoxLayout()

        self.grid_minor_lay=QGridLayout()  

        self.btn_1=QPushButton("1")
        self.btn_2=QPushButton("2")
        self.btn_3=QPushButton("3")
        self.btn_4=QPushButton("4")
        self.btn_5=QPushButton("5")
        self.btn_6=QPushButton("6")
        self.btn_7=QPushButton("7")
        self.btn_8=QPushButton("8")
        self.btn_9=QPushButton("9")
        self.btn_0=QPushButton("0")
        self.btn_0.setStyleSheet("background-color: skyblue;")

        self.btn_bolish=QPushButton("/")
        self.btn_qoshish=QPushButton("+")
        self.btn_kopaytirish=QPushButton("*")
        self.btn_ayrish=QPushButton("-")
        self.btn_barobar=QPushButton("=")
        self.btn_barobar.setStyleSheet("background-color: green; color: white;")
            
        self.btn_c=QPushButton("C")
        self.btn_c.setStyleSheet("background-color: red; color: black")

        self.btn_backspace=QPushButton("⌫")
        self.btn_backspace.setStyleSheet("background-color: orange; color: black")
        self.grid_minor_lay.addWidget(self.btn_backspace,0,2,1,2)
        self.grid_minor_lay.addWidget(self.btn_c,0,0,1,2)
        

        self.main_lay.addWidget(self.btn_1,0,0)
        self.main_lay.addWidget(self.btn_2,0,1)
        self.main_lay.addWidget(self.btn_3,0,2)
        self.main_lay.addWidget(self.btn_bolish,0,3)
        self.main_lay.addWidget(self.btn_4,1,0)
        self.main_lay.addWidget(self.btn_5,1,1)
        self.main_lay.addWidget(self.btn_6,1,2)
        self.main_lay.addWidget(self.btn_kopaytirish,1,3)
        self.main_lay.addWidget(self.btn_7,2,0)
        self.main_lay.addWidget(self.btn_8,2,1)
        self.main_lay.addWidget(self.btn_9,2,2)
        self.main_lay.addWidget(self.btn_ayrish,2,3)
        self.main_lay.addWidget(self.btn_0,3,0)
        self.main_lay.addWidget(self.btn_barobar,3,1,1,2)
        self.main_lay.addWidget(self.btn_qoshish,3,3)
        
        self.v_main_lay.addWidget(self.edit_lane)
        self.v_main_lay.addLayout(self.grid_minor_lay)
        self.v_main_lay.addLayout(self.main_lay)


        self.setLayout(self.v_main_lay)


        self.btn_1.clicked.connect(self.yozish)
        self.btn_2.clicked.connect(self.yozish)
        self.btn_3.clicked.connect(self.yozish)
        self.btn_4.clicked.connect(self.yozish)
        self.btn_5.clicked.connect(self.yozish)
        self.btn_6.clicked.connect(self.yozish)
        self.btn_7.clicked.connect(self.yozish)
        self.btn_8.clicked.connect(self.yozish)
        self.btn_9.clicked.connect(self.yozish)
        self.btn_0.clicked.connect(self.yozish)

        self.btn_bolish.clicked.connect(self.yozish)
        self.btn_ayrish.clicked.connect(self.yozish)
        self.btn_qoshish.clicked.connect(self.yozish)
        self.btn_kopaytirish.clicked.connect(self.yozish)

        self.btn_barobar.clicked.connect(self.hisoblash)

        self.btn_backspace.clicked.connect(self.orqaga)

        self.btn_c.clicked.connect(self.tozalash)

        

    def yozish(self):
        tugma = self.sender()
        a=self.edit_lane.text()
        b=tugma.text()

        if a=="0 ga bo'lish mumkin emas":
            a=""
        elif a=="sintaktik xato yuz berdi":
            a=""
        elif a=="Error":
            a=""

        self.edit_lane.setText(a+b)

    def hisoblash(self):
        try:
            a=self.edit_lane.text()
            b=eval(a)
            self.edit_lane.setText(str(b))
        except ZeroDivisionError:
            self.edit_lane.setText("0 ga bo'lish mumkin emas")
        except SyntaxError:
            self.edit_lane.setText("sintaktik xato yuz berdi")
        except NameError:
            self.edit_lane.setText("Error")
            
        

    def orqaga(self):
        self.edit_lane.backspace()
        

    def tozalash(self):
        self.edit_lane.clear()


app=QApplication([])
win=MyWindow()
win.show()
app.exec_()



