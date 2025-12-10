"""
interentten veri çekmemizisaglayan ve parcalamamızı saglayan 
request ve BeatifulSoup modüllerini öğrenecegiz  (kurduk)

şimdi web sayfalrındakı verıleır elde edebılırız 
web sayfalrımız html dokumanlrından olusuyor o yuzden bılemk gerek 
"""
""" 
! şimdi veri alacagımız web sıtesıne gıdleım  (https://yellowpages.com.tr/)
ordakı bul yerıne enkara yazarsak ankradakı fırmlar bızım onumuze gelicekk 
şimdi bız bu verılerı python ıle cekıcez 
ılk once sag tık sayfa kaynagını goruntuluyoruz , 
burayı acınca tum sayfamızı olusturan kodlaırn html etıketlerını gorebliriz
bız o kodları alıp parcalayabılırız 
"""
import requests
from bs4 import BeautifulSoup
url="https://yellowpages.com.tr/ara?q=ankara"

# cok sık gırdıgım ıcın bot benı engellmesın dıye baslık ekldım hala ızın vermedı 
headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
}

import random
import time

# bot anlamasın dıye 
time.sleep(random.uniform(1, 3))  # 1 ile 3 saniye arasında rastgele bekle
response = requests.get(url, headers=headers)


# (değişken)
response= requests.get(url, headers =headers) # requestın ııcndekı get fonksıyonunu kullanıyoz , get ıcıne yazılan url ıle o 
#sayfanın butun ozlıklerıne sahıp olcaz 

# bilgileri çektık mı kontrol edelım
print(response) # 200 derse dogru çalısıyor demek

# ! cok kez deedım dıye olmadı galıba engellendım sonra yıne dene

html_iceriği = response.content # content dıyıncesayafanın html kodu gelcek 

# sıdmı sayfayı parcalıyorız
soup =BeautifulSoup(html_iceriği,"html.parser")

# web sayfasını goruntulemek için prettify fonksıyonu kullanılır
print(soup.find_all("a")) # a etiketli yerleır almak istiyrouz demek 
# a etiketerlinin bulunfugu bır liset dondurcek bıze

for i in soup.find_all("a"):
    print(i)
    print(i.get("href")) # sadece href etıketının ııncekı blgılerı getıırken
    print("**********")

# sireketlerı aratamıstık y aankaradakı orda sırketler hep bı boyle dıkdortgen beyaz bıseyın ıcınde yazıyor
# onlara ulasmak ıcın bı butonun ustune gıt sag tık -> incele orda dıvin içinde lınk bı yer cıkcak

# fırmaların bulundugu bloklardakı dıv etıketlerını almak ıstıyorum demek
"""
interentten veri çekmemizisaglayan ve parcalamamızı saglayan 
request ve BeatifulSoup modüllerini öğrenecegiz  (kurduk)

şimdi web sayfalrındakı verıleır elde edebılırız 
web sayfalrımız html dokumanlrından olusuyor o yuzden bılemk gerek 
"""
""" 
! şimdi veri alacagımız web sıtesıne gıdleım  (https://yellowpages.com.tr/)
ordakı bul yerıne enkara yazarsak ankradakı fırmlar bızım onumuze gelicekk 
şimdi bız bu verılerı python ıle cekıcez 
ılk once sag tık sayfa kaynagını goruntuluyoruz , 
burayı acınca tum sayfamızı olusturan kodlaırn html etıketlerını gorebliriz
bız o kodları alıp parcalayabılırız 
"""
import requests
from bs4 import BeautifulSoup
url="https://yellowpages.com.tr/ara?q=ankara"

# cok sık gırdıgım ıcın bot benı engellmesın dıye baslık ekldım hala ızın vermedı 
headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
}

import random
import time

# bot anlamasın dıye 
time.sleep(random.uniform(1, 3))  # 1 ile 3 saniye arasında rastgele bekle
response = requests.get(url, headers=headers)


# (değişken)
response= requests.get(url, headers =headers) # requestın ııcndekı get fonksıyonunu kullanıyoz , get ıcıne yazılan url ıle o 
#sayfanın butun ozlıklerıne sahıp olcaz 

# bilgileri çektık mı kontrol edelım
print(response) # 200 derse dogru çalısıyor demek

# ! cok kez deedım dıye olmadı galıba engellendım sonra yıne dene

html_iceriği = response.content # content dıyıncesayafanın html kodu gelcek 

# sıdmı sayfayı parcalıyorız
soup =BeautifulSoup(html_iceriği,"html.parser")

# web sayfasını goruntulemek için prettify fonksıyonu kullanılır
print(soup.find_all("a")) # a etiketli yerleır almak istiyrouz demek 
# a etiketerlinin bulunfugu bır liset dondurcek bıze

# mesela sımdı de dv etıketlerını alalım ama butun dıvlerı degıl fırmalrın buludugu bloklrdakıleri
print(soup.find_all("div",{"class":"yp-poi-box-2"})) # clası orda yazan dıvlerı al


# ! İMDB TOP250 FİLMERLİNİ İNTENN CEKCEZ
import requests
from bs4 import BeautifulSoup

url="https://www.imdb.com/chart/top" # burdakı 250 fılmın adınıve oylarını(puanını) almaya çalıscaz 

# Tarayıcıyı taklit etmek için başlık ekliyoruz
headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36"
}

response = requests.get(url, headers=headers) # response degıken bzıde reqest ııcndekı get fonk kullanıyoruz 

print(response) # verıy ıalabıldıkmı dıye bakcaz 200 demeli , butun verı response ıcınde 

# response degıkenı ıcınden sayfanın kaynagını allaım
html_icerigi = response.content #içeriik burda 
# web sıtesını parse edıyoruz parcalıyoruz
soup= BeautifulSoup(html_icerigi,"html.parser")

# artık sayfadkı fılmlerın bulundugu yerlerı almamız gerek , bir filme gel sag tık ıncele de
""" h3 class posteri
basligi
...
boyle sıralı varlar ordan ıstedıklerımızı alcaz
"""

# sayafda baslıkar td etıketı altında tıtleColum degıksennınde gorunuyor 
for i in soup.find_all("h3",{"class":"ipc-title__text"}): # hpesınde farklı oluyor sıteye gıdıp ıncele dıyım h3 e dıgerıne bakmak laızm
    # print(i) bu etıketle getırır
    print(i.text) # sadece film isimlerini getırır
    print("*************")



# 
# ! REQUESTS VE JSON KULLNARAK DÖVIZ UYGULMASI YAACAZ 
""" bunun ıcın fıxer.io sitesinden bilgilerimizi json objesi olarak alıp bu bıgılerle Doları turk lırasına cervırme gıbı ışlemler gercekletırmcez

json objelerı pythondakı sozluk gıbıdır oyle kullanılır 
örn;

{
    "isim" : " mustafa mrat",
    "soyiism" : "coskun",
    "numara" : 12345,
    "ozellkkler" :
                {
                    "hobi" :"gitar calmak" ,
                    "iş" : programlama eğitimi"
                }
}
"""
import requests

url="https://api.apilayer.com/fixer/latest"

birinci_doviz =input("birinci doviz")
ikinci_doviz =input("ikinci doviz")

response =requests.get(url + birinci_doviz)

json_verisi =response.json() # cektıgımız verının json formatına gelmesını ıstıyoruz 
print(json_verisi) # para bırımmlerını vercek
"""base= usd                          verir bu prınt
rates= ... para birimleri...""" 

print(json_verisi["rates"],[ikinci_doviz]) # ratese karıslık gelen json obemız dondu
# artık para bırımlerı lıstelendıgıne gore burda TRY yi arayabiliriz 1 doların kasılıgını gostercek USD TRY

# ********* eskı surum yukardakı gıbı apı guvenlık anahtarı gerektırmeden oluyormus 

# ******* sımdıkınde apı ıle yapcaz 

# ! REQUESTS VE JSON KULLANARAK DÖVIZ UYGULAMASI YAPACAĞIZ 
""" Bunun için Fixer.io sitesinden bilgilerimizi JSON objesi olarak alıp bu bilgilerle 
Doları Türk lirasına çevirme gibi işlemler gerçekleştireceğiz.

JSON objeleri Python'daki sözlük gibidir, öyle kullanılır. 
Örn:

{
    "isim" : "Mustafa Murat",
    "soyisim" : "Coskun",
    "numara" : 12345,
    "ozellikler" : 
                {
                    "hobi" : "gitar çalmak",
                    "iş" : "programlama eğitimi"
                }
}
"""

import requests

# Fixer.io API URL
url = "https://api.apilayer.com/fixer/latest"

# API Anahtarı (Fixer.io'dan almanız gerekiyor)
api_key = "YOUR_API_KEY"  # Buraya kendi API anahtarınızı girin.

# Döviz bilgilerini kullanıcıdan alıyoruz
birinci_doviz = input("Birinci döviz (örn: USD): ").upper()
ikinci_doviz = input("İkinci döviz (örn: TRY): ").upper()

# API isteği için başlıklar
headers = {
    "apikey": api_key
}

# İstek gönderiyoruz
response = requests.get(url, headers=headers)

# Cevabı kontrol ediyoruz
if response.status_code == 200:
    # JSON formatına dönüştürüyoruz
    json_verisi = response.json()
    
    # Döviz kurlarını alıyoruz
    rates = json_verisi["rates"]
    
    # Kullanıcının istediği ikinci döviz birimini kontrol ediyoruz
    if ikinci_doviz in rates:
        kur = rates[ikinci_doviz]
        print(f"1 {birinci_doviz} = {kur} {ikinci_doviz}")
    else:
        print(f"{ikinci_doviz} için bir kur bilgisi bulunamadı.")
else:
    print("Hata oluştu. Durum kodu:", response.status_code)


# ***************************
""" 
bız free hesaptan uye olduk o yuzden ıstedıgımz her requestı yazamıyrouz mesela doları jaban yenıne cevırmemeyız ama yazılımcılık kullanarak 
2 sininde degrrını bulup (1 adetını)
birbirine bolersek karıslıgını buluruz

fizer.io dan uye oldum ben ordan dashboarda gır
orda apı key ve url var """

#!  bu bızım urllı apı key bunu cromeye yazıp enter deyınce 1 request atmıs oluyoruz ve bıze json verılerı verıyro
""" tek yapabıldıgımız request 
data.fixer.io/api/latest?access_key=649fdd72280cc8cc4d0252260061a601
"""

#tarayıcıda request ettım 
"""
{
  "success": true,
  "timestamp": 1737551656,
  "base": "EUR",
  "date": "2025-01-22",
  "rates": {
    "AED": 3.836297,
    "AFN": 78.506858,
    "ALL": 98.333642,
    "AMD": 419.139382,
    "ANG": 1.882735,
    "AOA": 955.127958,
    "ARS": 1092.497162,
    "AUD": 1.660557,
    "AWG": 1.880023,
    "AZN": 1.779268,
    "BAM": 1.95646,
    "BBD": 2.109222,
    "BDT": 127.392973,
    "BGN": 1.955783,
    "BHD": 0.393678,
    "BIF": 3091.057502,
    "BMD": 1.044457,
    "BND": 1.413584,
    "BOB": 7.218262,
    "BRL": 6.273953,
    "BSD": 1.044657,
    "BTC": 0.000009985029,
    "BTN": 90.316899,
    "BWP": 14.448805,
    "BYN": 3.41867,
    "BYR": 20471.363591,
    "BZD": 2.098418,
    "CAD": 1.497057,
    "CDF": 2961.036809,
    "CHF": 0.945027,
    "CLF": 0.037873,
    "CLP": 1045.031246,
    "CNY": 7.577015,
    "CNH": 7.594657,
    "COP": 4483.750855,
    "CRC": 525.379741,
    "CUC": 1.044457,
    "CUP": 27.678119,
    "CVE": 110.302208,
    "CZK": 25.144269,
    "DJF": 186.020078,
    "DKK": 7.461112,
    "DOP": 64.101623,
    "DZD": 140.946871,
    "EGP": 52.547172,
    "ERN": 15.66686,
    "ETB": 133.624277,
    "EUR": 1,
    "FJD": 2.412748,
    "FKP": 0.860201,
    "GBP": 0.844463,
    "GEL": 2.976578,
    "GGP": 0.860201,
    "GHS": 15.82596,
    "GIP": 0.860201,
    "GMD": 75.727573,
    "GNF": 9030.046099,
    "GTQ": 8.074724,
    "GYD": 218.450552,
    "HKD": 8.133476,
    "HNL": 26.594971,
    "HRK": 7.707623,
    "HTG": 136.41667,
    "HUF": 410.973274,
    "IDR": 16931.436599,
    "ILS": 3.695253,
    "IMP": 0.860201,
    "INR": 90.213696,
    "IQD": 1368.461622,
    "IRR": 43958.600171,
    "ISK": 146.485418,
    "JEP": 0.860201,
    "JMD": 163.915293,
    "JOD": 0.740833,
    "JPY": 162.766661,
    "KES": 135.382299,
    "KGS": 91.338092,
    "KHR": 4211.440803,
    "KMF": 500.451686,
    "KPW": 940.01171,
    "KRW": 1496.143252,
    "KWD": 0.321904,
    "KYD": 0.87059,
    "KZT": 544.186175,
    "LAK": 22786.795739,
    "LBP": 93545.216458,
    "LKR": 311.956726,
    "LRD": 206.840764,
    "LSL": 19.300411,
    "LTL": 3.084011,
    "LVL": 0.631782,
    "LYD": 5.138733,
    "MAD": 10.423766,
    "MDL": 19.482479,
    "MGA": 4896.675233,
    "MKD": 61.53751,
    "MMK": 3392.356653,
    "MNT": 3549.066106,
    "MOP": 8.379887,
    "MRU": 41.608036,
    "MUR": 48.546599,
    "MVR": 16.089832,
    "MWK": 1811.419717,
    "MXN": 21.46388,
    "MYR": 4.633737,
    "MZN": 66.739339,
    "NAD": 19.300411,
    "NGN": 1624.298454,
    "NIO": 38.443152,
    "NOK": 11.754177,
    "NPR": 144.507438,
    "NZD": 1.838607,
    "OMR": 0.402042,
    "PAB": 1.044657,
    "PEN": 3.896533,
    "PGK": 4.253435,
    "PHP": 60.995211,
    "PKR": 291.299258,
    "PLN": 4.229187,
    "PYG": 8262.78728,
    "QAR": 3.812686,
    "RON": 4.976526,
    "RSD": 117.122297,
    "RUB": 103.161815,
    "RWF": 1465.58737,
    "SAR": 3.918197,
    "SBD": 8.844473,
    "SCR": 15.265299,
    "SDG": 627.719042,
    "SEK": 11.469071,
    "SGD": 1.412665,
    "SHP": 0.860201,
    "SLE": 23.761487,
    "SLL": 21901.747816,
    "SOS": 597.004245,
    "SRD": 36.6657,
    "STD": 21618.157899,
    "SVC": 9.141084,
    "SYP": 13580.034138,
    "SZL": 19.285598,
    "THB": 35.348093,
    "TJS": 11.433283,
    "TMT": 3.655601,
    "TND": 3.315718,
    "TOP": 2.446228,
    "TRY": 37.237718,
    "TTD": 7.096428,
    "TWD": 34.166812,
    "TZS": 2618.97937,
    "UAH": 43.8754,
    "UGX": 3844.315204,
    "USD": 1.044457,
    "UYU": 45.715421,
    "UZS": 13569.577416,
    "VES": 57.689126,
    "VND": 26205.434311,
    "VUV": 124.000071,
    "WST": 2.925344,
    "XAF": 656.181491,
    "XAG": 0.03384,
    "XAU": 0.000379,
    "XCD": 2.822698,
    "XDR": 0.804875,
    "XOF": 656.178348,
    "XPF": 119.331742,
    "YER": 260.070213,
    "ZAR": 19.295022,
    "ZMK": 9401.367664,
    "ZMW": 29.119126,
    "ZWL": 336.314833
  }
}
"""




















 