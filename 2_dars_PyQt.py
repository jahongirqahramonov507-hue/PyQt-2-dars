# --------------------- QMessageBox ------------------------------------------




# from PyQt5.QtWidgets import QApplication, QWidget, QLabel,QGridLayout, QLineEdit, QPushButton, QVBoxLayout, QHBoxLayout,QMessageBox
# from PyQt5.QtCore import Qt 

# class MyWindow(QWidget):
#     def __init__(self):
#         super().__init__()

#         self.v_main_lay=QVBoxLayout()

#         self.btn=QPushButton("BOSMA")
#         self.btn.clicked.connect(self.Bosma)
#         self.v_main_lay.addWidget(self.btn)


#         self.setLayout(self.v_main_lay)
#     def Bosma(self):
#         self.msg=QMessageBox()
#         self.msg.setText("nimaga bosding😠")
#         # self.msg.setIcon(QMessageBox.Warning)
#         # self.msg.setIcon(QMessageBox.Information)
#         # self.msg.setIcon(QMessageBox.Question)
#         # self.msg.setIcon(QMessageBox.Critical)
#         self.msg.setStandardButtons(QMessageBox.Cancel | QMessageBox.Ok | QMessageBox.Yes |QMessageBox.No)
#         self.msg.buttonClicked.connect(self.Test)
        
#         self.msg.exec_()

#     def Test(self,obj):
#         matn=obj.text()

#         if matn=="&Yes":
#             self.setStyleSheet("background: green")

#         elif matn=="&No":
#             self.setStyleSheet("background: red")

#         elif matn=="OK":
#             self.setStyleSheet("background: blue")

#         else:
#             self.setStyleSheet("background: yellow")


# app=QApplication([])
# win=MyWindow()

# win.show()
# app.exec_()
    

# --------------------- QCheckBox ------------------------------------------

# from PyQt5.QtWidgets import QApplication, QWidget, QLabel,QGridLayout, QLineEdit, QPushButton, QVBoxLayout, QHBoxLayout,QMessageBox,QCheckBox
# from PyQt5.QtCore import Qt 

# class MyWindow(QWidget):
#     def __init__(self):
#         super().__init__()

#         self.v_main_lay=QVBoxLayout()

#         self.btn=QPushButton("Moshina Bozor")
#         self.h_btn_lay=QHBoxLayout()

#         self.c1=QCheckBox("Audi -> $125000")
#         self.c2=QCheckBox("BMW -> $12000")
#         self.lst=[self.c1,self.c2]

#         self.btn_back.hide()
#         self.v_main_lay.addWidget(self.lbl)
#         for cb in self.lst:
#             self.v_main_lay.addWidget(cb)

#         self.btn_exit.clickjed.connect(exit)


#         self.btn_ok=QPushButton("OK")

#     def Ok(self):
#         self.btn_ok.hide()
#         self.btn_back.show()
#         self.btn_buy.show()
#         self.sum=0
#         for cb in self.lst:
#             if cb.isChecked():
#                 self.sum+=int(cb.split("$")[1])
#             else:
#                 cb.hide()
        
#         self.lbl.setText(f"Sizdan ${self.sum}")

#     def Back(self):
#         self.btn_ok.show()
#         self.btn_back.hide()
#         self.btn_buy.hide()

#         self.lbl.settext("moshina bozor")

#         for cb in self.lst:
#             cb.show()


#     def Buy(self):
#         if self.sum==0:
#             xabar="Tashrif uchun rahmat"
#         else:
#             xabar="xarid uchun rahmat"

#         self.msg=QMessageBox()
#         self.msg.settext(xabar)
#         self.setIcon(QMessageBox.Information)
#         self.msg.buttonclicked.connect(self.Test)


#         self.msg.exec_()
#     def Test(self):
#         self.lbl.settext("moshina bozor")
#         for cb in self.lst:
#             cb.show()
#             cb.setChecked(False)
#         self.btn_ok.show()
#         self.btn_back.hide()
#         self.btn_buy.hide()
        



# app=QApplication([])
# win=MyWindow()

# win.show()
# app.exec_()


# --------------------- QRadioBox ------------------------------------------


# from PyQt5.QtWidgets import QApplication, QWidget, QLabel,QGridLayout, QLineEdit, QPushButton, QVBoxLayout, QHBoxLayout,QMessageBox, QRadioButton
# from PyQt5.QtCore import Qt 

# class MyWindow(QWidget):
#     def __init__(self):
#         super().__init__()

#         self.v_main_lay=QVBoxLayout()

#         self.r1=QRadioButton("men")
#         self.r2=QRadioButton("sen")
#         self.r3=QRadioButton("u")

#     def Check(self):
#         if self.r1.isChecked():
#             QMessageBox.information(self, "info", "Correct")
#         else:
#             QMessageBox.critical(self, "error","xato")


# app=QApplication([])
# win=MyWindow()

# win.show()
# app.exec_()


# --------------------- QComboBox ------------------------------------------



# from PyQt5.QtWidgets import QApplication, QWidget, QLabel,QGridLayout, QLineEdit, QPushButton, QVBoxLayout, QHBoxLayout,QMessageBox, QRadioButton, QComboBox,QListWidget


# class MyWindow(QWidget):
#     def __init__(self):
#         super().__init__()
#         self.setStyleSheet("font-size:35px")
#         self.v_main_lay=QVBoxLayout()
#         self.h_lay = QHBoxLayout()

#         self.lbl = QLabel("Dasturlash tillari: ")

#         self.cmb = QComboBox()

       
#         self.cmb.addItems(["sql","Html"])
#         self.cmb.activated[str].connect(self.Test)
#         self.cmb.addItem("C")
#         self.cmb.addItem("GO")
#         self.cmb.addItems(["Python", "C++", "C#", "R", "PhP"])

#         self.lst_wdg = QListWidget()
#         self.lst_wdg=QListWidget()

#         self.h_lay.addWidget(self.lbl)
#         self.h_lay.addWidget(self.cmb)

#         self.v_main_lay.addLayout(self.h_lay)
#         self.v_main_lay.addWidget(self.lst_wdg)

#         self.setLayout(self.v_main_lay)


#     def Test(self, matn):
#         self.lst_wdg.clear()
#         if matn == "Python":
#             self.lst_wdg.addItem(f"print('Salom dunyo')")
            
#         elif matn == "C":
#             self.lst_wdg.addItem(f'''#include <stdio.h>
# int main()
#     printf("Salom Dunyo")
# ''')

# app=QApplication([])
# win=MyWindow()

# win.show()
# app.exec_()

# from PyQt5.QtWidgets import QApplication, QWidget, QLabel, QPushButton, QVBoxLayout, QHBoxLayout, QMessageBox, QRadioButton

# class MyWindow(QWidget):
#     def __init__(self):
#         super().__init__()

#         self.setStyleSheet("font-size:25px")

#         self.v_main_lay = QVBoxLayout()
#         self.h_btn_lay = QHBoxLayout()

#         self.lbl = QLabel("WHICH CLUB IS THE BEST")

#         self.r1 = QRadioButton("Paxtakor")
#         self.r2 = QRadioButton("Neftchi")
#         self.r3 = QRadioButton("Bunyodkor")
#         self.r4 = QRadioButton("Nasaf")

#         self.btn_check = QPushButton("Check")
#         self.btn_check.clicked.connect(self.Check)

#         self.btn_exit = QPushButton("Exit")
#         self.btn_exit.clicked.connect(exit)

#         self.h_btn_lay.addWidget(self.btn_check)
#         self.h_btn_lay.addWidget(self.btn_exit)

#         self.v_main_lay.addWidget(self.lbl)
#         self.v_main_lay.addWidget(self.r1)
#         self.v_main_lay.addWidget(self.r2)
#         self.v_main_lay.addWidget(self.r3)
#         self.v_main_lay.addWidget(self.r4)
#         self.v_main_lay.addLayout(self.h_btn_lay)

#         self.setLayout(self.v_main_lay)

#     def Check(self):
#         if self.r1.isChecked():
#             QMessageBox.information(self, "info", "Correct")
#         else:
#             QMessageBox.critical(self, "error", "Incorrect")

# app = QApplication([])
# win = MyWindow()
# win.show()
# app.exec_()






# from PyQt5.QtWidgets import QApplication, QWidget, QLabel, QLineEdit, QPushButton, QVBoxLayout, QHBoxLayout, QMessageBox, QCheckBox

# class MyWindow(QWidget):
#     def __init__(self):
#         super().__init__()

#         self.setStyleSheet("font-size: 25px")

#         self.v_main_lay = QVBoxLayout()
#         self.h_btn_lay = QHBoxLayout()

#         self.lbl = QLabel("Moshina Bozor")

#         self.c1 = QCheckBox("Audi -> $125000")
#         self.c2 = QCheckBox("RR -> $500000")
#         self.c3 = QCheckBox("Buggati -> $1500000")
#         self.c4 = QCheckBox("Bentley -> $250000")
#         self.c5 = QCheckBox("Porsche -> $400000")
#         self.c6 = QCheckBox("Ferrari -> $1500000")
#         self.c7 = QCheckBox("Lamborghini -> $800000")
#         self.c8 = QCheckBox("Nissan GTR -> $450000")
#         self.c9 = QCheckBox("Range Rover -> $350000")
#         self.c10 = QCheckBox("Matiz -> $1500")
#         self.lst = [self.c1, self.c2, self.c3, self.c4, self.c5,
#                     self.c6, self.c7, self.c8, self.c9, self.c10]

#         self.btn_ok = QPushButton("OK")
#         self.btn_ok.clicked.connect(self.Ok)

#         self.btn_back = QPushButton("<<<")
#         self.btn_back.clicked.connect(self.Back)
#         self.btn_back.hide()

#         self.btn_buy = QPushButton("Buy")
#         self.btn_buy.clicked.connect(self.Buy)
#         self.btn_buy.hide()

#         self.btn_exit = QPushButton("Exit")
#         self.btn_exit.clicked.connect(exit)

#         self.h_btn_lay.addWidget(self.btn_ok)
#         self.h_btn_lay.addWidget(self.btn_back)
#         self.h_btn_lay.addWidget(self.btn_buy)
#         self.h_btn_lay.addWidget(self.btn_exit)

#         self.v_main_lay.addWidget(self.lbl)
#         for cb in self.lst:
#             self.v_main_lay.addWidget(cb)
#         self.v_main_lay.addLayout(self.h_btn_lay)

#         self.setLayout(self.v_main_lay)

#     def Ok(self):
#         self.btn_ok.hide()
#         self.btn_back.show()
#         self.btn_buy.show()

#         self.sum = 0

#         for cb in self.lst:
#             if cb.isChecked():
#                 self.sum += int(cb.text().split('$')[1])
#             else:
#                 cb.hide()

#         self.lbl.setText(f"Sizdan ${self.sum}")

#     def Back(self):
#         self.btn_back.hide()
#         self.btn_buy.hide()
#         self.btn_ok.show()

#         self.lbl.setText("Moshina Bozor")

#         for cb in self.lst:
#             cb.show()

#     def Buy(self):
#         if self.sum==0:
#             habar = "Tashrifingiz uchun rahmat"
#         else:
#             habar = "Haridingiz uchun rahmat"

#         self.msg = QMessageBox()
#         self.msg.setText(habar)
#         self.msg.setIcon(QMessageBox.Information)
#         self.msg.buttonClicked.connect(self.Test)
#         self.msg.exec_()

#     def Test(self):
#         self.lbl.setText("Moshina Bozor")

#         for cb in self.lst:
#             cb.show()
#             cb.setChecked(False)

#         self.btn_back.hide()
#         self.btn_buy.hide()
#         self.btn_ok.show()

# app = QApplication([])
# win = MyWindow()
# win.show()
# app.exec_()
