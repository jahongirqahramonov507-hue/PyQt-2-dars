om PyQt5.QtWidgets import QApplication, QWidget, QLabel,QGridLayout, QLineEdit, QPushButton, QVBoxLayout, QHBoxLayout,QMessageBox, QRadioButton, QComboBox,QListWidget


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

