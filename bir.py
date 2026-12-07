# from PyQt5.QtWidgets import QApplication, QWidget, QLabel, QLineEdit, QPushButton


# app = QApplication([])
# win = QWidget()

# win.setStyleSheet("font-size:20px")

# # win.move(100, 500)
# win.setFixedSize(400, 200)
# # win.setGeometry(100, 500, 250, 500)

# lbl_name = QLabel("Name: ", win)
# lbl_name.move(20, 30)

# lbl_password = QLabel("Pasword:", win)
# lbl_password.move(20, 80)

# edit_name = QLineEdit(win)
# edit_name.move(130, 30)

# edit_password = QLineEdit(win)
# edit_password.move(130, 80)

# lbl_natija = QLabel(win)
# lbl_natija.move(100, 160)

# def Ok():
#     name = edit_name.text()
#     pasw = edit_password.text()
#     edit_name.clear()
#     edit_password.clear()
#     # print(f"{name} {pasw}")
#     lbl_natija.setText(f"{name} {pasw}")
#     lbl_natija.adjustSize()

# btn = QPushButton("OK", win)
# btn.move(130, 120)
# btn.clicked.connect(Ok)

# win.show()
# app.exec_()

# 1-masala


# from PyQt5.QtWidgets import QApplication, QWidget, QLabel, QLineEdit, QPushButton


# app = QApplication([])
# win = QWidget()

# win.setStyleSheet("font-size:20px")

# win.setFixedSize(400, 200)


# lbl_age=QLabel("Age: " , win)
# lbl_age.move(20, 30)

# edit_age=QLineEdit(win)
# edit_age.move(80,30)

# lbl_natija = QLabel(win)
# lbl_natija.move(100, 160)

# def Ok():
#     age=edit_age.text()
#     natija =2026-int(age)

#     edit_age.clear()
#     print(natija) 
#     lbl_natija.setText(f"siz {natija} da tug'ilgansiz")
#     lbl_natija.adjustSize()

# btn = QPushButton("OK", win)
# btn.move(130, 120)
# btn.clicked.connect(Ok)

# win.show()
# app.exec_()


# 2-masala
# from PyQt5.QtWidgets import QApplication, QWidget, QLabel, QLineEdit, QPushButton


# app = QApplication([])
# win = QWidget()

# win.setStyleSheet("font-size:20px")

# # win.move(100, 500)
# win.setFixedSize(400, 200)
# # win.setGeometry(100, 500, 250, 500)

# lbl_name = QLabel("Name: ", win)
# lbl_name.move(20, 30)

# lbl_password = QLabel("Pasword:", win)
# lbl_password.move(20, 80)

# edit_name = QLineEdit(win)
# edit_name.move(130, 30)

# edit_password = QLineEdit(win)
# edit_password.move(130, 80)

# lbl_natija = QLabel(win)
# lbl_natija.move(100, 160)

# def Ok():
#     name = edit_name.text()
#     pasw = edit_password.text()
    
    
#     lbl_natija.setText(f"{name} {pasw}")
#     lbl_natija.adjustSize()

# def clearing():
#     edit_name.clear()
#     edit_password.clear()

# btn = QPushButton("OK", win)
# btn.move(130, 120)
# btn.clicked.connect(Ok)

# btn2=QPushButton("Clear",win)
# btn2.move(20,120)
# btn2.clicked.connect(clearing)

# win.show()
# app.exec_()

# 3-masala


# from PyQt5.QtWidgets import QApplication, QWidget, QLabel, QLineEdit, QPushButton


# app = QApplication([])
# win = QWidget()

# win.setStyleSheet("font-size:20px")
# win.setGeometry(500, 500, 500, 500)

# btn1=QPushButton("Red",win)
# btn1.move(180, 120)

# btn2=QPushButton("Yellow",win)
# btn2.move(180, 210)

# btn3=QPushButton("Green",win)
# btn3.move(180, 300)


# def red():
#     win.setStyleSheet("front-size:20px;background:red")

# def yellow():
#     win.setStyleSheet("front-size:20px;background:yellow")
# def green():
#     win.setStyleSheet("front-size:20px;background:green")

# btn1.clicked.connect(red)
# btn2.clicked.connect(yellow)
# btn3.clicked.connect(green)



# win.show()
# app.exec_()


# 4-masala
# from PyQt5.QtWidgets import QApplication, QWidget, QLabel, QLineEdit, QPushButton


# app = QApplication([])
# win = QWidget()

# win.setStyleSheet("font-size:20px")

# win.setFixedSize(400, 200)


# lbl_name = QLabel("Name: ", win)
# lbl_name.move(20, 30)

# lbl_lastname = QLabel("Last name: ", win)
# lbl_lastname.move(20, 80)

# lbl_yosh=QLabel("Yosh: ", win)
# lbl_yosh.move(20, 130)

# name=input("name: ")
# ism=QLabel(f"{name}",win)
# ism.move(130, 30)

# last=input("last: ")
# familiya=QLabel(f"{last}",win)
# familiya.move(130, 80)


# yosh=input("yosh: ")
# yosh_e=QLabel(f"{yosh}",win)
# yosh_e.move(130,130)



# win.show()
# app.exec_()


#  -------------- LAYOUT ---------------------------------------------

# from PyQt5.QtWidgets import QApplication, QWidget, QLabel, QLineEdit, QPushButton, QVBoxLayout

# class MyWindow(QWidget):
#     def __init__(self):
#         super().__init__()

#         self.v_main_lay = QVBoxLayout()

#         self.btn_red = QPushButton("RED")
#         self.btn_red.clicked.connect(self.Red)

#         self.btn_yellow = QPushButton("YELLOW")
#         self.btn_yellow.clicked.connect(self.Yellow)

#         self.btn_green = QPushButton("GREEN")
#         self.btn_green.clicked.connect(self.Green)

#         self.v_main_lay.addWidget(self.btn_red)
#         self.v_main_lay.addWidget(self.btn_yellow)
#         self.v_main_lay.addWidget(self.btn_green)

#         self.setLayout(self.v_main_lay)

#     def Red(self):
#         self.setStyleSheet("background: red")

#     def Yellow(self):
#         self.setStyleSheet("background: yellow")

#     def Green(self):
#         self.setStyleSheet("background: green")

# app = QApplication([])
# win = MyWindow()
# win.show()
# app.exec_()


# #  2
# from PyQt5.QtWidgets import QApplication, QWidget, QLabel, QLineEdit, QPushButton, QVBoxLayout, QHBoxLayout

# class MyWindow(QWidget):
#     def __init__(self):
#         super().__init__()

#         self.setStyleSheet("font-size:25px")

#         self.v_main_lay = QVBoxLayout()
#         self.h_edit_lay = QHBoxLayout()
#         self.h_btn_lay = QHBoxLayout()

#         self.edit_usd = QLineEdit()
#         self.edit_usd.setPlaceholderText("usd...")

#         self.edit_uzs = QLineEdit()
#         self.edit_uzs.setPlaceholderText("uzs...")

#         self.lbl = QLabel()

#         self.btn_clear = QPushButton("Clear")
#         self.btn_clear.clicked.connect(self.Clear)

#         self.btn_change = QPushButton("Change")
#         self.btn_change.clicked.connect(self.Change)

#         self.btn_exit = QPushButton("Exit")
#         self.btn_exit.clicked.connect(exit)

#         self.h_edit_lay.addWidget(self.edit_usd)
#         self.h_edit_lay.addWidget(self.edit_uzs)

#         self.h_btn_lay.addWidget(self.btn_clear)
#         self.h_btn_lay.addWidget(self.btn_change)
#         self.h_btn_lay.addWidget(self.btn_exit)

#         self.v_main_lay.addLayout(self.h_edit_lay)
#         self.v_main_lay.addWidget(self.lbl)
#         self.v_main_lay.addLayout(self.h_btn_lay)

#         self.setLayout(self.v_main_lay)

#     def Clear(self):
#         self.lbl.clear()
#         self.edit_uzs.clear()
#         self.edit_usd.clear()

#     def Change(self):
#         usd = self.edit_usd.text()
#         uzs = self.edit_uzs.text()

#         if usd and uzs or usd=="" and uzs=="":
#             self.lbl.setText("Bitta maydonni to'ldirish shart")
#         elif usd:
#             self.lbl.setText(f"{round(float(usd) * 12000, 2)} so'm")
#         else:
#             self.lbl.setText(f"${round(float(uzs) / 12000, 2)}")

# app = QApplication([])
# win = MyWindow()
# win.show()
# app.exec_()


# from PyQt5.QtWidgets import QApplication, QWidget, QLabel, QLineEdit, QPushButton, QVBoxLayout, QHBoxLayout

# class MyWindow(QWidget):
#     def __init__(self):
#         super().__init__()

#         # self.setStyleSheet("font-size:25px")

#         self.v_main_lay=QVBoxLayout()

#         self.label_1=QLabel("Python")
#         self.label_2=QLabel("Java")
#         self.label_3=QLabel("HTML")

#         self.v_main_lay.addWidget(self.label_1)
#         self.v_main_lay.addWidget(self.label_2)
#         self.v_main_lay.addWidget(self.label_3)

#         self.setLayout(self.v_main_lay)

# app=QApplication([])
# win=MyWindow()
# win.show()
# app.exec_()


from PyQt5.QtWidgets import QApplication, QWidget, QLabel,QGridLayout, QLineEdit, QPushButton, QVBoxLayout, QHBoxLayout

class MyWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setStyleSheet("font-size:25px")

        self.main_lay=QGridLayout()

        self.btn_1=QPushButton("1")
        self.btn_2=QPushButton("2")
        self.btn_3=QPushButton("3")
        self.btn_4=QPushButton("4")
        self.btn_5=QPushButton("5")
        self.btn_6=QPushButton("6")
        self.btn_7=QPushButton("7")
        self.btn_8=QPushButton("8")
        self.btn_9=QPushButton("9")

        self.main_lay.addWidget(self.btn_1,0,0)
        self.main_lay.addWidget(self.btn_2,0,1)
        self.main_lay.addWidget(self.btn_3,0,2)
        self.main_lay.addWidget(self.btn_4,1,0)
        self.main_lay.addWidget(self.btn_5,1,1)
        self.main_lay.addWidget(self.btn_6,1,2)
        self.main_lay.addWidget(self.btn_7,2,0)
        self.main_lay.addWidget(self.btn_8,2,1)
        self.main_lay.addWidget(self.btn_9,2,2)

        self.setLayout(self.main_lay)



app=QApplication([])
win=MyWindow()
win.show()
app.exec_()