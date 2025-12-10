# 
# ! smtp modulu ile maıl gonderme
#toplu maıl gondermede kullanılabırı 
""" 
mail atmak ıcın bır tane SMTP serverına ihtiyacımız olacagı ıcın bız bu derste GMAİL SMTP Server'ına baglanarak maıl atma işlemlerini gerceklesştirecegız

https://myaccount.google.com/lesssecureapps = gmaılın guvensız uygulamalara acılmasını saglar 
"""

import smtplib # smpt servere baglamak ıcın bunları dahıl etmemız gerek
from email.time.multipart import MIMEMultipart # bu mıme mesaj govdemızı  yanı mesaj yapımızı oluturcak
from email.mime.text import MIMEText # mesjada yazacak degıkenı de bu mımetextden seccez
import sys # hata mesajımızı ekrana bu modul sayesınde bastırcaz

mesaj =MIMEMultipart() # bu maıl yapısını kulanaraj bır mesaj olsturuyoruz

# mesaj bızım sozlugmuz ve from da bır degıksneımız ona da yanındakı degerı verdık
# from maılın kımden gıdecegı
mesaj["From"] ="eminehusuluogullari@gmail.com"

# mailin kime gıdcegı 
mesaj["to"] ="eminehusuluogullari@gmail.com"
#mailin konusu 
mesaj["subject"] ="smtp mail gonderme"

# gonderılecek olan mesaj ıcerıgı
yazi= """

smtp ile mail gondeiyorum
emine husuluogullari


"""

# bızım bu metnımıız yukrdakı mesaj yapısı ,  govdesyle gıtmesı ıcın 
mesaj_govdesi = MIMEText(yazi,"plain") # plaın normal yazı seklı demek

# mesaj govdemızı mesaj yapımıza atmıs oluyoruz
mesaj.attach(mesaj_govdesi)

# artık halletık ve mesaj servere baglanmmaız gerek

try: # baglanamak ıstedıgımız serverden nesne olustrudk
    mail = smtplib.SMTP("smtp.gmail.com",587) #gmail 587. porta baglanmaya ızın verıyor cunku 
    mail.ehlo() # sservere baglanma 
    mail.starttls() # gırecegımız bılgıler sıfrelensın dıye
    mail.login("eminehusuluogullari@gmail.com","sifrem") # mail ve sifresi yazcaksın ve gırıs ypacak
    mail.sendmail(mesaj["from"],mesaj["to"],mesaj.as_string()) # ve gonderıyoruz
    # baglantıyı keser
    print("mail basaiyla gonderildi")
    mail.close()

except:# butun sorunlar ıcın genel bır yanıt yazıyourz
    sys.stderr.write("bir sorun oluştu")
    sys.stderr.flush() # buffere yazılanın anıden ekrana verılmeısnı saglr

    #  buffer = veri geçici olarak saklanan bir bellek alanı

# ! pillow modulu ile fotograf ve resim işlemlerini gönderecegiz

from PIL import Image , ImageFilter # resimeri acıp uzeınde ıslem yapabılcez demek 
image = Image.open("emineYuz.jpg") # image ıcındekı openı kullanrak bu resmı acamk ıstıyoruz dıyoruz
image.show() # resmi gosterelim

# Görüntüyü JPEG olarak kaydetmeden önce RGB moduna dönüştür
# JPEG formatı, RGBA (kırmızı, yeşil, mavi ve alfa kanalı) modunu desteklemez; 
image = image.convert("RGB")

image.save("sima.jpg") # goruntuyu farklı ısımle kaydetme

image.rotate(180).save("sima2.jpg") # resmi 180 derece dondur tekrar kaydet

image.convert(mode="L").save("sima3.jpg") # grı tonlamalı kaydeder

degistir =(960,600)
image.thumbnail(degistir) # thumbnailo goruntu verıdıgmız sekılde boyutlandırır
# image.save("sima3.jpg") # sureklı olmasın dıye kaydetmedım ben de

image.filter(ImageFilter.GaussianBlur(7)).save("sima4.jpg") # bulanıklastırma yaptık deger arttıkca bulanıklık artar

""" sımıde gruntu kıpmayı gorcez onun ıcınde photoscape 
kullanaz kı nerden kırpcagımızı bullaım 
# programa gır duzenleyıcı sec ordan fotonu bul 
asagıdan kırp de ve ıstedıgın alanı cız 
sol yukarı ust ve sag asagı noktalrı bulunca 
zaten kırpcak alanın kordınatlarını bulmus oluruz 
o yuzden seklin ustunde o noktalara gelerek bul

(299,73) (625,378)  4 lu bır tuple sekılde olusturcaz 
#  Bir tuple, Python'da sıralı, değiştirilemez (immutable) veri yapısıdır.
"""

kirpilacak_alan=(299,73,625,378)
image.crop(kirpilacak_alan).save("sima10.jpg")














