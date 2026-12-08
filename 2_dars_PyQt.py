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


# --------------------- VAZIFA ------------------------------------------------


from PyQt5.QtWidgets import QApplication, QWidget, QLabel,QGridLayout, QLineEdit, QPushButton, QVBoxLayout, QHBoxLayout,QMessageBox, QRadioButton, QComboBox,QListWidget


class MyWindow(QWidget):
    def __init__(self): 
        super().__init__()

        self.setStyleSheet("font-size:25px")

        self.v_main_lay=QVBoxLayout()

        self.edit_name=QLineEdit()
        self.edit_name.setPlaceholderText("name...")
        self.edit_second=QLineEdit()
        self.edit_second.setPlaceholderText("second...")
        self.edit_age=QLineEdit()
        self.edit_age.setPlaceholderText("age...")

        self.h_jins_lay=QHBoxLayout()

        self.lbl_jins=QLabel("Gender: ")
        self.rm=QRadioButton("Male")
        self.rw=QRadioButton("Female")

        self.h_jins_lay.addWidget(self.lbl_jins)
        self.h_jins_lay.addWidget(self.rm)
        self.h_jins_lay.addWidget(self.rw)


        self.hududlar = {
    "Buxoro": [
        "Romitan", "Olot", "Buxoro", "Vobkent", "G'ijduvon",
        "Kogon", "Qorako'l", "Qorovulbozor", "Peshku",
        "Jondor", "Shofirkon"
    ],
    "Samarqand": [
        "Oqdaryo", "Bulung'ur", "Jomboy", "Ishtixon",
        "Kattaqo'rg'on", "Qo'shrabot", "Narpay", "Payariq",
        "Pastdarg'om", "Paxtachi", "Samarqand", "Nurobod",
        "Urgut", "Tayloq"
    ],
   
    "Andijon": [
        "Oltinko'l", "Andijon", "Baliqchi", "Bo'ston",
        "Buloqboshi", "Jalaquduq", "Izboskan", "Ulug'nor",
        "Qo'rg'ontepa", "Asaka", "Marhamat", "Shahrixon",
        "Paxtaobod", "Xo'jaobod"
    ],


    "Jizzax": [
        "Arnasoy", "Baxmal", "G'allaorol", "Sharof Rashidov",
        "Do'stlik", "Zomin", "Zarbdor", "Mirzacho'l",
        "Zafarobod", "Paxtakor", "Forish", "Yangiobod"
    ],

    "Qashqadaryo": [
        "Ko'kdala", "G'uzor", "Dehqonobod", "Qamashi",
        "Qarshi", "Koson", "Kitob", "Mirishkor",
        "Muborak", "Nishon", "Kasbi", "Chiroqchi",
        "Shahrisabz", "Yakkabog'"
    ],

    "Navoiy": [
        "Konimex", "Qiziltepa", "Navbahor", "Karmana",
        "Nurota", "Tomdi", "Uchquduq", "Xatirchi"
    ],

    "Namangan": [
        "Mingbuloq", "Kosonsoy", "Namangan", "Norin",
        "Pop", "To'raqo'rg'on", "Uychi", "Uchqo'rg'on",
        "Chortoq", "Chust", "Yangiqo'rg'on",
        "Davlatobod", "Yangi Namangan"
    ],

    

    "Surxondaryo": [
        "Oltinsoy", "Angor", "Bandixon", "Boysun",
        "Muzrabot", "Denov", "Jarqo'rg'on", "Qumqo'rg'on",
        "Qiziriq", "Sariosiyo", "Termiz", "Uzun",
        "Sherobod", "Sho'rchi"
    ],

    "Sirdaryo": [
        "Oqoltin", "Boyovut", "Sayxunobod", "Guliston",
        "Sardoba", "Mirzaobod", "Sirdaryo", "Xovos"
    ],

    "Toshkent viloyati": [
        "Oqqo'rg'on", "Ohangaron", "Bekobod", "Bo'stonliq",
        "Bo'ka", "Quyichirchiq", "Zangiota", "Yuqorichirchiq",
        "Qibray", "Parkent", "Piskent", "O'rtachirchiq",
        "Chinoz", "Yangiyo'l", "Toshkent"
    ],

    "Farg'ona": [
        "Oltiariq", "Qo'shtepa", "Bog'dod", "Buvayda",
        "Beshariq", "Quva", "Uchko'prik", "Rishton",
        "So'x", "Toshloq", "O'zbekiston", "Farg'ona",
        "Dang'ara", "Furqat", "Yozyovon"
    ],

    "Xorazm": [
        "Bog'ot", "Gurlan", "Qo'shko'pir", "Urganch",
        "Hazorasp", "Tuproqqal'a", "Xonqa", "Xiva",
        "Shovot", "Yangiariq", "Yangibozor"
    ],

    "Toshkent shahri": [
        "Uchtepa", "Bektemir", "Yunusobod", "Mirzo Ulug'bek",
        "Mirobod", "Shayxontohur", "Olmazor", "Sergeli",
        "Yakkasaroy", "Yashnobod", "Yangihayot", "Chilonzor"
    ],
    "Qoraqalpog'iston Respublikasi": [
            "Amudaryo", "Beruniy", "Bo'zatov", "Qorao'zak",
            "Kegeyli", "Qo'ng'irot", "Qanliko'l", "Mo'ynoq",
            "Nukus", "Taxiatosh", "Taxtako'pir", "To'rtko'l",
            "Xo'jayli", "Chimboy", "Shumanay", "Ellikqal'a"
        ]
    
}

        self.h_hudud1=QHBoxLayout()
        self.lbl_shahar=QLabel("Region")
        self.cmd_shahar=QComboBox()
        self.cmd_shahar.addItems(self.hududlar.keys())
        self.cmd_shahar.currentTextChanged.connect(self.tumanlar)
        self.h_hudud1.addWidget(self.lbl_shahar)
        self.h_hudud1.addWidget(self.cmd_shahar)

        self.h_hudud2=QHBoxLayout()
        self.cmd_tuman=QComboBox()
        self.lbl_tuman=QLabel("District")
        self.tumanlar()
        
        self.h_hudud2.addWidget(self.lbl_tuman)
        self.h_hudud2.addWidget(self.cmd_tuman)

        self.h_btn_lay=QHBoxLayout()
        self.btn_submit=QPushButton("Submit")
        self.btn_submit.clicked.connect(self.submiting)
        self.btn_exit=QPushButton("Exit")
        self.btn_exit.clicked.connect(exit)
        self.h_btn_lay.addWidget(self.btn_submit)
        self.h_btn_lay.addWidget(self.btn_exit)

        self.v_main_lay.addWidget(self.edit_name)
        self.v_main_lay.addWidget(self.edit_second)
        self.v_main_lay.addWidget(self.edit_age)

        self.v_main_lay.addLayout(self.h_jins_lay)
        self.v_main_lay.addLayout(self.h_hudud1)
        self.v_main_lay.addLayout(self.h_hudud2)
        self.v_main_lay.addLayout(self.h_btn_lay)

        self.setLayout(self.v_main_lay)

    def submiting(self):
        name=self.edit_name.text()
        second=self.edit_second.text()

        if name=="":
            QMessageBox.warning(self,"Error", "Ismingizni kiritmadingiz🤨")
            return

        if second=="":
            QMessageBox.warning(self,"Error", "Familiyangizni kiritmadingiz🤔")
            return
     
        age=self.edit_age.text()
        if not age.isdecimal():
            QMessageBox.warning(self, "Error", "Yoshga raqam kiriting🤓")
            return
        if not 1<= int(age)<=120:
            QMessageBox.warning(self, "Error", "Yosh 1-120 oralig'ida bo'lishi kerak(👶-🧓)")
            return



        if self.rm.isChecked():
            jins="Male"
        
        elif self.rw.isChecked():
            jins="Female"
        else: 
            jins="Tanlanmagan"
        viloyat=self.cmd_shahar.currentText()
        tuman=self.cmd_tuman.currentText()

        self.msg=QMessageBox()
        self.msg.setIcon(QMessageBox.Information)
        self.msg.setText(f"""Assalomu aleykum! 😊 
Name: {name}
Second: {second}
Age: {age}
Gender: {jins}
Region: {viloyat}
District: {tuman}

Malumotlar saqlandi.
Foydalanganingiz uchun rahmat!🤝""")  
        self.msg.buttonClicked.connect(self.tozalash)

      
        self.msg.exec_()   

    def tozalash(self):
        self.edit_age.clear()
        self.edit_name.clear()
        self.edit_second.clear()

    def tumanlar(self):
        self.cmd_tuman.clear()
        self.cmd_tuman.addItems(self.hududlar[self.cmd_shahar.currentText()])



app=QApplication([])
win=MyWindow()

win.show()
app.exec_()



#  ---------------------- currentTextChanged va currentText ni ishlatishni o'rganganman ------------------------------------


       
#         self.mevalar = {
#     "Olma": 5000,
#     "Anor": 8000,
#     "Banan": 15000,
#     "Uzum": 12000
# }
#         self.lbl=QLabel("Narx")
#         self.cmd=QComboBox()

#         self.cmd.addItems(self.mevalar.keys())
#         self.cmd.currentTextChanged.connect(self.yozish)

#     def yozish(self):
#         meva=self.cmd.currentText()
#         self.lbl.setText(str(self.mevalar[meva]))






#         self.telefonlar = {
#     "Apple": ["iPhone 13", "iPhone 14", "iPhone 15"],
#     "Samsung": ["S23", "S24", "S25"],
#     "Xiaomi": ["Redmi 12", "Redmi 13", "Redmi 14"]
# }
#         self.cmd=QComboBox()
#         self.cmd.addItems(self.telefonlar.keys())
#         self.cmd.currentTextChanged.connect(self.yozish)


#         self.cmd_model=QComboBox()

       
#     def yozish(self):
#         self.cmd_model.clear()
#         self.cmd_model.addItems(self.telefonlar[self.cmd.currentText()])