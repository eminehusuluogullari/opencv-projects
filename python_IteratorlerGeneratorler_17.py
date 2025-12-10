"""
Python'da iterator ve generator kavramları, büyük veri kümeleriyle çalışırken belleği verimli kullanmayı sağlar. İkisi de verileri tek tek üretir, ancak farklı yöntemlerle.

**Iterator (Yineleyici):**  
Iterator, üzerinde sırasıyla gezilebilen ve her seferinde bir öğe döndüren bir yapıdır. Python'da bir iterator, `__iter__()` ve `__next__()` metotlarına sahip olan bir nesne olarak tanımlanır. Bu yapılar, koleksiyonlar (listeler, kümeler, vb.) üzerinde sırasıyla işlem yapmayı sağlar. Örneğin, bir listede her öğeye sırayla erişmek için kullanılabilir.

**Generator (Üreteç):**  
Generator, iterator'lara benzer şekilde, veri üzerinde sırasıyla gezinmek için kullanılan bir yapıdır, ancak farkı, tüm öğeleri bellekte saklamamak için her defasında bir öğe üretmesidir.
 Python'da `yield` anahtar kelimesi ile tanımlanır. Generator'lar, özellikle büyük veri setlerinde bellek verimliliği sağlar çünkü her defasında sadece bir öğe hesaplanır ve döndürülür.

 yield, Python'da generator (üreteç) fonksiyonları oluşturmak için kullanılan bir anahtar kelimedir.
return gibi çalışır ancak fonksiyonu tamamen sonlandırmaz, duraklatır ve kaldığı yerden devam ettirir.

"""
# ! iteratorler

liste=[1,2,3,4,5]
iterator  =iter(liste) # listeizdenbir iterator olusturuyoruz
print(iterator)
"""next(iterator) # ilk eleman gelir , 1
next(iterator) # bi sonrakı gelir ,2
"""
while True:
    try:
        print(next(iterator)) # listenin üstünde eleman kalana kadar ben bunu yapcam demek
    except StopIteration :# ileireyecek ıtersyon kalmayınca ,burda bıtcek
        break

# ! kendi iterablemizi olusturmak
"""bunun için sınıfları mutlaka __iler()__ ve __next()__ metodlarını tanımlanması gerekır ."""

# self parametresi zorunludur ve oluşturulan nesneyi temsil eder.
# __init__ = # class olusturdugumuzda contructer gorevı yappaar

class Kumanda():
    def __init__(self,kanalListesi): 
        self.kanalListesi=kanalListesi # ben bu kanalLstedeme gonderılen degerı esıtlıycem
        self.index = -1

    def __iter__(self):
        return self # objemızı dondurduk (ıterastore atamıs olduk)

    def __next__(self):
        self.index +=1 
        if self.index < len(self.kanalListesi):
            return self.kanalListesi[index]
        else: # index uzunlugu aşmıs 
            self.index = 1
            raise StoplIteration

kumanda =Kumanda(["atv","trt","fox","kanal d"])
iterator =iter(kumanda)
next(iterator)
for i in kumanda :
    print(i)

# ! generatorler
# once bunu kullanmadan yapalım

def kareleriAL():
    sonuc=[]

    for i in range(1,6):
        sonuc.append(i**2)
    return sonuc

print(kareleriAL)

# sımdı oyle yapalım 
def kareleriAL(): # artık lısteye gerek yok cunku bellket yer kaplamayacak
    for i in range(1,6):
       yield i**2 

generator =kareleriAL() # calıstırken de generate bır degıkene atayıp onu yazdırıryoruz 
print(generator)

# suanda generator objesınde hıc bır deger yok, degerler henuz uretılmedı
iterator = iter(generator) 
next(iterator) # yıledden deger ıstemezsen vermez o yuzden sıdmdı iteratorle bı sonrakı degere gecıyoru ve onu öğrenmek istediğimizi belirtiyoruz

# bir sonrakı degere gecınce onu uretcek ama oncekılere ulasmamız mumkun olmayack cunku generator depolama yapmıyor
# biz erısmeye caslımamssak yıeld kelımesı sonuc uretmez
# ilk deglerı uretmek ıcın tekraren generator uretılmesı gerek cunku next var ama gerı gelme yok

# ******** bunu generatore cevırelım , listeyı

liste=[i * 3 for i in range(5)]
generator = (i * 3 for i in range(5))
print(generator)

iterator =iter(generator) # iterasyonla ıstedıgımız degere gıdıyoruz
next(iterator)

# *** mesela ornek bır carpım tablosunu yazdırmak ıstıyoruz ama bunu hafızada tutmaya gerek yok tabı ;

def carpimTablosu():
    for i in range(1,5):
        for j in range(1,5):
            yield ("{} * {} = {}".format(i,j,i*j))

# iteratore atamadan for ile degerlerı almak ıstıyoruz
for i in carpimTablosu():
    print(i) # yıled satırında olusuyorr ya sonuc ıste onu i ile satır satır okuyoruz i satır demek oluyor okurken

# !soru iterableden
"""iterable bir sınıf ve generasorlerle fıbonaccı dızısı ornegı"""

class Kuvvet3(): # kupunu alma
    def __init__(self,max=0): # en falza kacıncı kuvvetını alaılcegımız
        self.max=max
        self.kuvvet=0

    def __iter__(self):
        return self
    
    def __next__(self):
        if(self.kuvvet <= self.max): # gerektıgı kadar kuvvet almadıysan alamya devam et
            sonuc = 3 ** self.kuvvet

            self.kuvvet += 1 # if ten cıkınca 

            return sonuc
        else:
            raise StopIteration # maxı gectıysek

kuvvetler = Kuvvet3(5)
"""
iterator =iter(kuvvet)
print(next(iterator)) # 3 un 0. kvvetını buluyor ilk 
# bı sonrakı cagırmadada 3 un 1. kuvvetınden 3 buluruz 
"""
# iterıable bır obje oldugu ıcın sımdıde for dongusuyle gormeye calısalım

for i in kuvvet :
    print(i)

# !soru generatorden
def fibonacci():
    a=1
    b=1
    yield a
    yield b # degerlerı boyle uretıryoruz

    while True: # bızden dger ıstedındıgı surece souza kadar uretecegımız ıcın whıle true yaptık
        a,b = b ,a+b # her a dgerımız b nın degerıne eşit olcak her b de a ve b nın toplamına esıt olcak
        yield b 

for sayi in fibonacci():
    if(sayi > 100000): # sayımız 100000 ı gecmısse duralım 
        break
    print(sayi) # yoksa yazdıralım
