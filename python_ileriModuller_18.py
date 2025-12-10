from  datetime import datetime # zaman ve tarıh ıslemlerı ıcın kullanılan modul
import locale # konumumuza gore bır dılle termınal ver demek may degil mayıs yazdrıması ııvn
locale.setlocale(locale.LC_ALL,"tr_TR.UTF-8") # tırnagın ıcıne yazdık

# ! datatime 

# print(datetime.now()) # suanı yazdirir
suan=datetime.now() # saat dk sn yıl gosterır

"""
print(suan.year) # sadece yılı almak ıstersek

print(suan.ctime()) # ayı ve gunu de gosteıır
"""

# ! strftime()
"""
yil bilgis almak ıcın = %Y
ay ismi icin = %B
gun ismi icin = %A
saat= %X
gün= %D
"""

# tarih ve saat için strftime kullanılır
print(suan.strftime("%D"))  # Tarihi MM/DD/YY formatında yazdırır

# ! timestamp() # içine verilen datetimeyı sanıyeye cevırır
saniye = suan.timestamp()
print(saniye)

# ! fromtimestamp() # sanıyeyı datetıme a cevırır
suan2= datetime.fromtimestamp(saniye)
print(suan2)

suan_zero = datetime.fromtimestamp(0) # 0. sanıye neye kasrılıkgelıyromus
print(suan_zero) #  1970-01-01 03:00:00 dıyor 
# pcciler o zamanlar 1970i baz almıslar o yzuden

# ! 2 tarıh arasıdandakı farkı bulma
tarih=datetime(2019,12,1) # nokta degıl vırgulle gırrr
suan=datetime.now()
fark= suan-tarih
print(fark) # +1876 days, 3:18:30.105372

# ! os modulu
"""işletim sistemi ile etkileşimde bulunmak için kullanılan bir modüldür. Dosya ve dizin işlemleri, çevresel değişkenlere erişim, işlem yönetimi ve daha birçok işlevi sağlar."""

import os
print(dir(os)) # bu modeulde kullnabılecegımız fonksıyonları gormemmızı saglar 

print(os.getcwd()) # oldugumuz projenın hangı dızınde oldugunu soyler

# !os.chdir("C:/Users/user/Desktop")
# buda dızını degıtırmeye yarar

# mesela bızim suan bulundugumuz dizinin altındakı proje ve klasorelrı lıstelemek için;
print(os.listdir)

for i in os.listdir(): # for alt alta yazdırsın dıye usttkeı yan yna yazdırıyordu
    print(i)

# bulundugumuz dızının altın yenı pproje olustrumata yarar
os.mkdir("deneme.py") # klasorun altına 

# iç ice tekte olusturmak ıcın
os.makedirs("Deneme2/Deneme3") # once 2 yı olstursun onun altına da 3 ü

# ! os.rmdir("deneme2/deneme3") # 2 nin altındakı 3 u sıl

# ! os.removedire("denem2/deneme3") # hem 2 hem 3 ü herseyı sılmek ıcın , içinde yazan

# ! os.rename("test.txt","test2.txt") # testın adını test2 olarak degiştir

# projenın butun ozlleıkleırnı bıze verır
print(os.stat("python_ileriModuller_18.py").st_time) # dosyanın olusturulma zamanını verırı

#! os.walk(..) , içindeki adresın konumunun ııcınde bulununan dosyalrın adını dondurur sırayla

for i in os.walk("C:/Users/user/Desktop"):
    print(i)

# yukrdakı gıbı olunca bır cok bılgı gelıyordu bızde sadece ıstedıkerımızı aldık
for klasor_yolu , klasor_isimleri,dosya_isimleri in os.walk("C:/Users/user/Desktop"):
    print("klassor yolu", klasor_yolu)
    print("klasor_isimleri",klasor_isimleri)
    print("dosya isimleri",dosya_isimleri)

# ! sys modulu
import sys
sys.exit() # fonksıyon burda  durur sonrası çalışmaz 

# ! stdin = işleminizin (process) kullanıcıdan ınput almasını saglar  
# ! stdout = bu standart dosya , işlemimizin (procses) çıktı vermesını saglar
# ! stderr = işlmenizin hata mesjalrını çıktı vermek için kullanılır

sys.stderr.write("bu bir hata mesajidir\n")
"""sys.stdout normal çıktı için kullanılırken, sys.stderr hata mesajlarını ayırmak için kullanılır."""
sys.stdout.write("bu normal bir mesajdir")
sys.stderr.flush()

"""sys.stderr.flush()
.flush(): Python'da tamponlanmış çıktıyı hemen ekrana yazdırmak için kullanılır.
Normalde çıktı işlemleri tamponlanır (yani bir süre biriktirilir), ancak .flush() çağrıldığında birikmiş tüm veriler hemen yazılır.
Bu, hata mesajlarının gecikmeden gösterilmesini sağlar."""

print(sys.argv) 
"""
! anlamadım
 sys.argv, Python'da komut satırından verilen argümanları temsil eden bir listeyi içerir. Bu, bir Python betiğini çalıştırırken komut satırında belirtilen argümanları programa geçirmenizi sağlar."""

