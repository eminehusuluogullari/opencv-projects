# PyQt5 ile arayuz geliştiriyoruz
import sys
from PyQt5 import QtWidgets,QtGui # burda pencereleri,butonları  kullancaz o yuzden dahıl ettık

# calısabılcek tutorıal----> zetcode.com/gui/pyqt5

def Pencere():
    #bu satır, uygulamanızın temelini oluşturan bir uygulama nesnesi (application object) yaratır.
    app =QtWidgets.QApplication(sys.argv) # qtwigest ıcınen Qapplication clası olsuturur ,her programda olması gerek

    pencere =QtWidgets.QWidget() # pencere olusturuyoruz 
    pencere.setWindowTitle("PyQt5 ders 1") # pencere adımız
    
    etiket1 = QtWidgets.QLabel(pencere) # pencereye yazanacgımız deger olan etiket1
    etiket2 = QtWidgets.QLabel(pencere) # etıket2 de pencereye yapıstırılsın


    etiket1.setText("burasi bir yazi") # sol ust koseye gıder
    etiket1.move(200,30) # etıketımızı buraya tasıyorz
    etiket2.move(50,50) # yazının uzerıne gelmesın dıye ayarladdım bunu
    etiket2.setPixmap(QtGui.QPixmap("elYazisi.png")) # goruntuyu pencereye koymak ıcın

    pencere.setGeometry(100,100,500,500) # ilk 2 deger pencere masaustunde olsuturuluken hangı noktadan baslayacagını belırtır 
    # dıger 2 sı de pencerenın boyutunu

    pencere.show() 
    sys.exit(app.exec_()) # her porjede olması gerek
    """
sys.exit(app.exec_()) ifadesi,
 bir PyQt5 veya PySide6 uygulamasında olay döngüsünü (event loop) başlatmak ve uygulamanın düzgün bir şekilde kapanmasını sağlamak için kullanılır.
 
 sys.exit()
  programın sonlandırılmasını sağlar ve işlem sistemine bir çıkış kodu döndürür."""

# Fonksiyonu çağırdığınızdan emin olun pencere acılması ıcın
if __name__ == "__main__":
    Pencere()

# 
# ! buton ekleme 
import sys 
from PyQt5 import QtWidgets,QtGui

def Pencere():
    app= QtWidgets.QApplication(sys.argv)
    
    pencere=QtWidgets.QWidget()
    pencere.setWindowTitle("PyQt5 Ders 3")

    buton= QtWidgets.QPushButton(pencere) # tıklama butonumuzu pencereye eklıyoruz
    buton.setText("burasi bir butondur ")
    buton.move(50,50)

    etiket=QtWidgets.QLabel(pencere)
    etiket.setText("merhaba dunya")
    etiket.move(50,100)

    pencere.setGeometry(100,100,500,500)
    pencere.show()
    sys.exit(app.exec_())

Pencere() # fonksıyonu cagırmazsan sonuc gelmez

# 
# ! horizontal ve vertical box olusturma
"""
PyQt5'te horizontal (yatay) ve vertical (dikey) düzenler oluşturmak için QHBoxLayout (yatay kutu düzeni) ve QVBoxLayout (dikey kutu düzeni) kullanabilirsiniz. Bu düzenler, widget'ların düzenli bir şekilde hizalanmasını sağlar."""

import sys 
from PyQt5 import QtWidgets,QtGui
"""sımdı okeyları pencere dırket yerleştırmıycez once layout a sonra onu da pencereye yerleştircem"""

def Pencere():
    app= QtWidgets.QApplication(sys.argv)
    okay=QtWidgets.QPushButton("tamam")
    cancel=QtWidgets.QPushButton("iptal")

    h_box=QtWidgets.QHBoxLayout()  # QHBoxLayout widgetlerin yatayda sıralanmasını saglar 

    h_box.addWidget(okay)
    h_box.addWidget(cancel)
    # suanda pencere boyutunu degıstırınce butonlarda oarantılı degsıyor
    h_box.addStretch() # butonalrı yerleştırıdkten sonra saga dogru bosluk bırak demek oluyor 
    # aslında bu saga bolsuk bırakmaya yaramaz genel anlmda bosluk bırkaır
    # sadece bız once butonları sola yerlstırıp sonra bunu cagırıp bosluk bırakınca bosluk sagda oldu
    #artık butonlar sola yaslandı ve sağa dogru ılerlemıyorlar

    pencere=QtWidgets.QWidget()
    pencere.setWindowTitle("PyQt5 ders 4")

    pencere.setLayout(h_box)

    pencere.setGeometry(100,100,500,500)
    pencere.show()
    sys.exit(app.exec_())

Pencere() # fonksıyonu cagırmazsan sonuc gelmez


# ! butonlarımızı sag alta yerleştırırız
import sys
from PyQt5 import QtWidgets

def Pencere():
    app = QtWidgets.QApplication(sys.argv)
    
    # Butonlar oluşturuluyor
    okay = QtWidgets.QPushButton("Tamam")
    cancel = QtWidgets.QPushButton("İptal")
    
    # Yatay kutu (h_box) oluşturuluyor ve butonlar ekleniyor
    h_box = QtWidgets.QHBoxLayout()
    h_box.addStretch()  # Sol tarafa boşluk bırak
    h_box.addWidget(okay)
    h_box.addWidget(cancel)
    
    # Dikey kutu (v_box) oluşturuluyor
    v_box = QtWidgets.QVBoxLayout()
    v_box.addStretch()  # Üst tarafa boşluk bırak
    v_box.addLayout(h_box)  # h_box'u en alta ekle
    
    # Pencere oluşturuluyor ve layout ekleniyor
    pencere = QtWidgets.QWidget()
    pencere.setWindowTitle("PyQt5 Ders 4")
    pencere.setLayout(v_box)
    pencere.setGeometry(100, 100, 500, 500)
    pencere.show()
    
    sys.exit(app.exec_())

Pencere()

 # ! butonalra fonskıyonel ozellık kazandırma

import sys
from PyQt5 import QtWidgets

class Pencere(QtWidgets.QWidget) : # bu pencere QTWidgetsten kalıtım alsın ıstıyoruz
    def __init__(self):
        super().__init__() # mıras aldıgı Witget fonksıyonunu kullanıyor
        self.init_ui() # herseyı yaptıgımız o fonksıyon

    def init_ui(self):
        self.yazi_alani =QtWidgets.QLabel("bana henuz tiklanmadi")
        self.buton=QtWidgets.QPushButton("bana tikla")
        self.say= 0

        v_box =QtWidgets.QVBoxLayout() # v_box ile yanı alt alta dızayn yapcz hızlaı
        v_box.addWidget(self.buton)
        v_box.addWidget(self.yazi_alani)
        v_box.addStretch() # bosluk bırao demek

        h_box=QtWidgets.QHBoxLayout() # yanyna dızayn yapcaz 
        h_box.addStretch() #bosluk yapcaz 
        h_box.addLayout(v_box) # bir düzenin (layout) içine başka bir düzen eklemek için kullanılır. Bu, düzenleri birleştirerek daha karmaşık bir arayüz tasarlamanıza olanak tanır.
        h_box.addStretch()

        # h_box oldu cunku bız v yıde h ye atıp bırlestırdık ya
        self.setLayout(h_box) # (pencerenin veya bileşenin) düzenini ayarlamak için kullanılır.

        #yukrda yazdıgımız butona tıklayınca gelecek kısım ıcın burda connect clıck yapıyoruz
        self.buton.clicked.connect(self.click)

        self.show()

    def click(self):# butona tıklayınca gelecek olan baglantı kurudgumuz fonkısyon
        self.say += 1 # kacıncı tıklayısımız oldugunu soylıuycek
        self.yazi_alani.setText("bana " + str(self.say) +" tiklandi") # onceden tanımlanmıs olan bu yazı alaını kendımıze gore degıstırcez


    
app= QtWidgets.QApplication(sys.argv) # once uygulamamızı olusturuyoruz
pencere=Pencere()
sys.exit(app.exec_()) # kapatıyoruz uygullamamıız

#***ekran geldi ama butonlarımız pencre boyutuna gore esnek oldu (sadece v varken enseneme oluyor h de kouyuyoruz sımdı )

# ! OLineedit ve inputlarla programı geliştirme

import sys
from PyQt5 import QtWidgets

class Pencere (QtWidgets.QWidget) : # klaıtım aldı
    
    def __init__(self):
        super().__init__() # kalıtım aldıgımız sınıfı burda cagoırıyoruz 
        self.init_ui() # işlemleri yaptıgımız fonksıyonumuzu çagırıyoruz

    def init_ui(self): 
        self.yazi_alani =QtWidgets.QLineEdit() # input alani olusturuyoruz 
        self.temizle =QtWidgets.QPushButton("temizle") # tiklama butonu olusturuyoruz
        self.yazdir=QtWidgets.QPushButton("yazdir")

        v_box =QtWidgets.QVBoxLayout() # yatayda hızalama yapıyoruz

        v_box.addWidget(self.yazi_alani)
        v_box.addWidget(self.temizle)
        v_box.addWidget(self.yazdir)  # butonlarımızıda hızalamaya ekledık 
        v_box.addStretch() # boslulumuzu olusturduk

        self.setLayout(v_box) #vırtucle boxı ekledık 
        self.temizle.clicked.connect(self.click) # temzıle butonumuza tıklayınca gelecek olan fonksıyonu baglıyoruz
        self.yazdir.clicked.connect(self.click)
        self.show() 

    def click(self):
        sender=self.sender()
        #  yukrda pencere clasında QWidgets ı mıras aldık ya buda aslında o mıras aldıgımız yerın bır fonkıyonu
        # bızde sımdı onu kullancaz 
        # onun ıışlevııde temızle mı yoksa yazdır mı ynaı hangı butona basıldıgını tespıt etmek
        if sender.text() == "temizle": # sender temzılye esıtse 
            self.yazi_alani.clear()
        else:
            print(self.yazi_alani.text()) # text kısmını ekrana ver


app =QtWidgets.QApplication(sys.argv)
pencere=Pencere()
sys.exit(app.exec_())


# ! kullanıcı gırıslı proje geliştiriyoruz verı tabanına baglanarak
# ! hersey dogru ama kullanıcılara bılgılerı dogru gırsemde hatalı dıyor ulasamıyorum
import sys
import sqlite3 # verıtabanı baglayacagız ya bu modul de lazım
from PyQt5 import QtWidgets 

class Pencere(QtWidgets.QWidget):

    def __init__(self):
        super().__init__()
        self.baglantiOlustur() # verıtabanıyla baglantıyı saglayacagımız yer
        self.init_ui()

    def baglantiOlustur(self):
        baglanti=sqlite3.connect("kullanicigirisi.db")

        self.cursor =baglanti.cursor() # verıtabanı baglantısında nesne olusturmak ıcın kullanılır

        self.cursor.execute("Create Table If not exists üyeler (kullanici_adi TEXT, parola TEXT)") # veritabanında SQL sorgusunu çalıştırmak için kullanılır.

        baglanti.commit() # yukrdakı sorgunun gcerlı olması ıcın guncelleme yapıyoruz

    def init_ui(self):
        self.kullaici_adi=QtWidgets.QLineEdit()
        self.parola=QtWidgets.QLineEdit() # input gırısleri
        self.parola.setEchoMode(QtWidgets.QLineEdit.Password) # burası tam anlamıyla bır parola gırısı oluyor gızlılık barındırır
        self.giris =QtWidgets.QPushButton("giris yap")
        self.yazi_alani=QtWidgets.QLabel("") # sunda burası bos eger kullanıcı dogru gırıs yapabılırse bılgıler ekranda verılcek

        v_box = QtWidgets.QVBoxLayout()

        v_box.addWidget(self.kullaici_adi)
        v_box.addWidget(self.parola)
        v_box.addWidget(self.yazi_alani)
        v_box.addStretch()
        v_box.addWidget(self.giris)
        # sunanda sagı solu esnıyor sagında solunda bosluk bırakıp daha gze hıtap den hale getırelım

        h_box=QtWidgets.QHBoxLayout()

        h_box.addStretch()# sola bosluk
        h_box.addLayout(v_box)
        h_box.addStretch() #saga bolsuk metını yazdıktan sorna

        #! addWidget: Bir QWidget (örneğin, bir buton ya da etiket) eklemek için kullanılır.
        #! addLayout: Bir layout (örneğin, QVBoxLayout) eklemek için kullanılır.

        self.setLayout(h_box) # HBoxLayout'u ana pencereye yerleştir
        self.setWindowTitle("kullanici girisi")
        self.giris.clicked.connect(self.login) # girise tıklayınca gıdılecek fonksıyona baglanıyor
        self.show() # penceremizi gosterdik

    def login(self):

        adi = self.kullaici_adi.text().strip() #{ strıpt arada gereksiz boslukk varsa siler}
        par = self.parola.text().strip() # databese gonderıp sorgulanacak degerlerımız bunlar 

        self.cursor.execute("Select * From üyeler where kullanici_adi = ? and parola = ?",(adi,par))

        data =self.cursor.fetchall() #(cursor). Veritabanı sorgularını çalıştırmak için kullanılır.
        # fetchall(): Bu, sorgunun sonucunda dönen tüm verileri çeker ve bir liste olarak döndürür.

        if len(data)==0 : # eger lıstede verı yoksa yanlıs gırmısız demektır
            self.yazi_alani.setText("boyle bir kullanici yok \n lutfen tekrar deneyin")
        else:
            self.yazi_alani.setText("hosgeldiniz " + adi)

app =QtWidgets.QApplication(sys.argv)
pencere=Pencere()
sys.exit(app.exec_())

# ** suan gırıs yap fonksıyonuna bgalamadık verıtabanını burasıı sadece arayuz 

# ** opencv ıcınde kullncıgırısı dıye bır verıtabanı olusmus


# ! checkbox kullanımı
"""bir kullanıcı arayüzü elemanıdır ve genellikle bir seçenek veya özelliğin etkinleştirilip devre dışı bırakılmasını sağlamak için kullanılır"""

import sys
from PyQt5.QtWidgets import QWidget,QApplication,QCheckBox,QLabel,QPushButton,QVBoxLayout

class Pencere(QWidget):
    
    def __init__(self):
        super().__init__()
        self.init_ui()

    def init_ui(self):

        self.checkbox =QCheckBox("python'i seviyor musunuz ?")
        self.yazi_alani=QLabel("")
        self.buton=QPushButton("bana tikla")

        v_box=QVBoxLayout()

        v_box.addWidget(self.checkbox)
        v_box.addWidget(self.yazi_alani)
        v_box.addWidget(self.buton)

        self.setLayout(v_box) # sistemizmize hızlamayı alıyrouz
        self.setWindowTitle("check box")

        # lambda koymazsak fonksıyon cagrısı yapmıs olururz ama labdayla fonksıyon objesı gondemrıs oluyourz
        # connect ıcıne de fonksıyon objesı gondermmeız gerek
        self.buton.clicked.connect(lambda: self.click(self.checkbox.isChecked(),self.yazi_alani)) # once baglantıyı kurduk sonraada ıschecked ile tıklandımı checkbox a dıye bakıyoruz
        # ısaretlenmiss true olcak yoksa false 
        self.show()

    def click (self,checkbox,yazi_alani):
        if checkbox:
            yazi_alani.setText("python'i seviyorsun harika")
        else:
            yazi_alani.setText("niye sevmiyorsun ?")

app=QApplication(sys.argv)
pencere=Pencere()
sys.exit(app.exec_())
