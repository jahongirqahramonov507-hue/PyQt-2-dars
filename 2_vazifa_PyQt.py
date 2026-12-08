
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