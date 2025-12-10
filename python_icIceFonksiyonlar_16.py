def fonksiyon(*args): # Fonksiyona kaç tane argüman verileceği belli olmadığında kullanılır.(demete donusturulıp)
    for i in args:
        print(i)

fonksiyon(1,2,3,4) #her biri satır satır bastırılır

def fonksiyon (isim,*args):
    print("isim",isim)

    print("**********")
    for i in args:
        print(i)

fonksiyon("murat",1,2,3,4,5)

"""Keyword Arguments (Anahtar Kelimeli Argümanlar) anlamına gelir.
Gönderilen argümanları bir sözlük (dictionary) olarak alır.
Fonksiyona parametreleri anahtar=değer formatında iletiriz"""

def fonksiyon(**kwargs):
    print(kwargs)

fonksiyon(isim="murat",soyisim="coskun",numara=12345)

def fonksiyon2(*args,**kwargs):
    for i in args:
        print(i)
    print("************")
    for i,j in kwargs.items():
        print(i,j)

# ! ic ice fonksıyonlar
"""pythonda fonskıyonlar da bırer obje oldukları ıcn hem bır tane degıskene atanabılırler , hemde baska bır fonksıoynuniçinde"""

def selamla(isim):
    print("selam",isim)

selamla("ayse")
merhaba=selamla # bır objeye esıtledık artık onun yerıne kullanabılırz
merhaba("kemal")

del selamla # selamla objesını sıler
merhaba("kemal") # ama bunu kullanabılrız

# fonksıyonlrda bır obje oldugu ıcın ıc ıce tanımlayabılrız
def fonksiyon():
    def fonksiyon2():
        print("kucuk fonksiyondan herkese merhaba")
    fonksiyon2()
    print("buyyuk fonksiyondan herkese merhaba")

fonksiyon() # once kucugun yazısı gelcek sonra buyugun

def fonksiyon3(*args):
    def toplama(args):
        toplam=0
        for i in args:
            toplam+=i
        return toplam
    
    print(toplama(args))

fonksiyon3(1,2,3,4,5,6,7,9) # 28 

def anafonksiyon(islem_adi):
    def toplama(*args):
        toplam=0
        for i in args:
            toplam +=i
        return toplam
    def carpim(*args):
        carpim=i
        for i in args:
            carpim *=i
        return carpim
    
    if islem_adi== "toplama":
        return toplama
    else:
        return carpim

fonk = anafonksiyon("toplama")
fonk(1,2,3,4,5,6,7,8) # 28  


def toplama(a,b):
    return a+b
def cikarma(a,b):
    return a-b
def carpma(a,b):
    return a*b
def bolme(a,b):
    return a/b

def anafonksiyon(fonk1,fonk2,fonk3,fonk4,islem_adi):
    if islem_adi == "toplama":
        print(fonk1(3,4))
    elif islem_adi == "cikarma":
        print(fonk2(10,3))
    elif islem_adi == "carpma":
        print(fonk3(3,5))
    elif islem_adi == "bolme":
        print(fonk4(10,4))
    else:
        print("gecersiz islem")

anafonksiyon(toplama,cikarma,carpma,bolme,"toplama") # 7
    
# ! decorator fonksiyon
"""decorator fonksıyonlar , pythonda fonkısyonlarımıza dınamık olarak ekstra ozellık ekledıgımız fonkısyonlardır ve decorator fonskıyonların kullanımı kod tekrarı yapmamızı engeller . pythonda decorator fonkısyonlar Flask gibi frameworklerde oldukca fazla kullanılrı """

import time # forların ne kadar surdugunu tespıt etmek ıcın
def kareleriHesapla(sayilar):
    sonuc=list()
    baslama=time.time() # time modulundekı tıme foksıyonubıze sn cınsınden deger verıcek
    for i in sayilar:
        sonuc.append(i**2)

    bitis=time.time()
    print("bu fonksiyon " + str(bitis-baslama) + " sn surdu")
    return sonuc

def kupleriHesapla(sayilar):
    sonuc=list()
    baslama=time.time()
    for i in sayilar:
        sonuc.append(i**3)

    bitis=time.time()
    print("bu fonksiyon " + str(bitis-baslama) + " sn surdu")
    return sonuc

kareleriHesapla(range(10000)) # 0 dan 10000 e butun degrlerı sırayla gonderıyor
kupleriHesapla(range(10000))

# zaman hespalamayı 2 fonksıyona da yazdık ama gereksız o yuzden sımdı decorator ıle daha sade yazcaz 
 # !
import time 
def zamanHesapla(func):
    def wrapper(sayilar): # sarmak paketlemek demekk
        baslama=time.time()
        sonuc=func(sayilar)
        bitis=time.time()
        print(func.__name__ + " " + str(bitis-baslama) + " sn surdu")
        return sonuc
    return wrapper 

@zamanHesapla
def kareleriHesapla(sayilar):
    sonuc=list()
    for i in sayilar:
        sonuc.append(i**2)
    return sonuc

# burda karelerı hepsla adonksıyonu asagıda cagırılınca calısacagında once zaman hesplaya gıdıyor 
@zamanHesapla
def kupleriHesapla(sayilar):
    sonuc=list()
    for i in sayilar:
        sonuc.append(i**3)
    return sonuc

kareleriHesapla(range(10000))
kupleriHesapla(range(10000))

"""Decorator Nedir?
Decorator, mevcut bir fonksiyonun davranışını değiştirmeden veya doğrudan içeriğini bozmadan, ona yeni özellikler eklememizi sağlayan özel bir yapıdır.

Yani bir fonksiyonu sarmalayarak ona ekstra özellikler katarız

"""
