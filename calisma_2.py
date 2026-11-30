"""input_sayi = float(input("Reqem daxil edin: "))
if input_sayi > 0 :
    print(f"reqem pozitivdir")
elif input_sayi < 0 :
    print(f'reqem neqativdir')
else:
    print(f'reqem 0-dir')"""


"""a = int(input("reqem daxil edin: "))
if a % 2 == 0:
    print(f"Cut reqemdir: {a}")
else: 
    print(f"tek reqemdir: {a}")
"""

"""
username = input("AD GIRIN: ").lower()
password = int(input("PASSWORD DAXIL EDIN: "))

if username == 'beast' and password == 1234:
    print("XOSGELDINIZZ!!")
else:
    print("zehmet olmasa melumatlari duz girin")"""

"""age = int(input("Yasinizi daxil edin: "))
if 0 <= age <= 12:
    print("Child")
elif 13 <= age <= 17:
    print("Teenager")
elif 18 <= age <= 64:
    print("Adult")
elif age >= 65:
    print("Senior")
else:
    print("Menfi yas daxil etmek qadagandir.!! ")
"""

"""try:
    a = int(input("Reqem giriniz: "))
    b = int(input("Reqem giriniz: "))
    c = int(input("Reqem giriniz: "))
    if a > b and a > c:
        print(f"{a} ededi {b} ve {c} ededinden boyukdur")
    elif b > a and b > c:
        print(f"{b} ededi {a} ve {c} ededinden boyukdur")
    elif c > a and c > b:
        print(f"{c} ededi {b} ve {a} ededinden boyukdur")
    elif a == b == c:
        print(f"{c} ve {b} ve {a} hamsi beraber ededlerdir")
except ValueError as e :
    print(e)
    print("yanlisliq oldu")
"""

"""correct_username = input("ad daxil edin: ")
correct_password = int(input("passwordunuzu daxil edin: "))

if correct_password == 1234 and correct_username == 'elton':
    print("Login Successful")
else:
    if correct_username != 'elton' and correct_password == 1234:
        print("Incorrect Username")
    elif correct_username == "elton" and correct_password != 1234:
        print("Incorrect Password")
        """

"""balans = float(input("hesabinizdaki balans: "))
cixartmaq = float(input("Cixartmaq isdediyiniz mebleg: "))

if balans > 0 and cixartmaq > 0:
    if balans >= cixartmaq and cixartmaq % 10 == 0:
        print(f'balansiniz: {balans}')
        print(f'cixartmaq isdediyiniz mebleg: {cixartmaq}')
        balans -= cixartmaq
        print('Emeliyyat ugurludur!')
        print(f'Yeni balans: {balans}')
    else:
        print("balans azdir cixardilan meblegden ve 10 a bolunmede problem askarlandi")
else:
    print("balans ve meblegde problem askarlandi")"""

"""
try:
    ayliq_maas = float(input("Aylıq maaşınız: "))
    kredit_borcu = float(input("Mövcud kredit borcunuz: "))
    kredit_meblegi = float(input("İstədiyiniz kredit məbləği: "))

    if kredit_meblegi <= 0 or ayliq_maas <= 0 or kredit_borcu < 0:
        print("Yanlış məlumat daxil etmisiniz!")

    elif ayliq_maas < 500:
        print("Kredit verilə bilməz!")

    elif kredit_borcu > ayliq_maas / 2:
        print("Mövcud borcunuz çoxdur. Kredit verilə bilməz!")

    else:
        if kredit_borcu == 0:
            if kredit_meblegi <= ayliq_maas * 10:
                print("Kredit təsdiqləndi!")
            else:
                print("Maksimum kredit limiti maaşın 10 mislidir!")

        else:
            if kredit_meblegi <= ayliq_maas * 5:
                print("Kredit təsdiqləndi!")
            else:
                print("Maksimum kredit limiti maaşın 5 mislidir!")

except ValueError:
    print("Zəhmət olmasa, rəqəm daxil edin!")
"""
"""try:
    kateqoriya = input("kateqoriya daxil edin: Electronics , Clothes , Books").lower()  
    alis_meblegi = float(input("Alis mebleginizi daxil edin: "))

    if alis_meblegi <= 0:
        print("zehmet olmasa duzgun meblegi qeyd edin")
    else:
        match kateqoriya:
            case 'Electronics':
                if alis_meblegi > 500:
                    endirim = alis_meblegi * 0.15
                else:
                    endirim = 0
                yekun_mebleg = alis_meblegi - endirim
                print(f"Endirim: 15%")
                print(f"Endirim meblegi: {endirim} AZN")
                print(f"Yekun mebleg: {yekun_mebleg} AZN")
            case 'clothes': 
                if alis_meblegi > 200:
                    endirim = alis_meblegi * 0.1
                else:
                    endirim = 0
                yekun_mebleg = alis_meblegi - endirim
                print(f"Endirim: 15%")
                print(f"Endirim meblegi: {endirim} AZN")
                print(f"Yekun mebleg: {yekun_mebleg} AZN")
            case 'books':
                if alis_meblegi > 100:
                    endirim = alis_meblegi * 0.05
                else:
                    endirim = 0
                yekun_mebleg = alis_meblegi - endirim
                print(f"Endirim: 15%")
                print(f"Endirim meblegi: {endirim} AZN")
                print(f"Yekun mebleg: {yekun_mebleg} AZN")
except ValueError as e:
    print('Zehmet olmasa duzgun melumat daxil edin')
    print(e)
"""

"""
counter = 1
while counter <= 100:
    print(counter , end = '-')
    counter += 1
"""

"""counter = 100
while counter >= 1:
    print(counter)
    counter -=1"""


"""counter = 0
counter_tek = 0
counter_cem = 0 
while counter <= 100:
    if counter % 2 == 0:
        counter_cem +=1
    else :
        counter_tek += 1
    counter += 1
print(f"Tek sayilar : {counter_tek}")
print(f"Cem sayilar : {counter_cem}")

"""
"""
counter = 0
counter_tek = 0
counter_cem = 0 
while counter <= 100:
    if counter % 2 == 0:
        counter_cem += counter
    else :
        counter_tek += counter
    counter += 1
print(f"Tek sayilar : {counter_tek}")
print(f"Cem sayilar : {counter_cem}")"""


"""haqq = 3
while haqq > 0:
    username = input("ad daxil edin: ").lower()
    password = input('password daxil edin: ')
    if username == 'elton' and password == 'elton123':
        print('hesaba ugurla daxil oldunuz! ')
        while True:
            try:
                a = float(input("reqem daxil edin: "))
                b = float(input("reqem daxil edin: "))
                islem_novu = input("Islem novu daxil edin: ")

                if islem_novu == 'e':
                    print("proqram dayandirildi")
                    break
                match islem_novu:
                    case '+' :
                        print(f'toplamin neticesi {a + b}')
                        break
                    case '-' :
                        print(f'cixmanin neticesi {a - b}')
                        break
                    case '*' :
                        print(f'vurmanin neticesi {a * b}')
                        break
                    case '/' :
                        print(f'bolmenin neticesi {a / b}')
                        break
            except ValueError:
                print("melumatlari duzgun qeyd edin")
            except ZeroDivisionError:
                print("sifira bolmek olmaz")
                break 
    else:
        haqq -= 1 
        print(f'haqqiniz azaldi {haqq}')
else:
    print('haqqiniz bitdi, hesab bloklandi!')
"""
"""try:
    imtahan_bali = float(input("Balinizi daxil edin: "))
    davamiyet_faizi = float(input("faiz daxil edin: "))
    lahiye_bali = float(input("lahiyeden topladiginiz bali daxil edin: "))
    telebe_kateqoriyaniz = input("Bachelor || Master || PhD : ").lower()
    yekun_mebleg = 0

    if imtahan_bali < 50 or davamiyet_faizi < 75:
        print("teqaud verilmir")
    elif imtahan_bali >= 90:
        print('500 azn teqaudunuz var!!')
        yekun_mebleg += 500
    elif 80 <= imtahan_bali <= 89:
        print("300 azn teqaudunuz var!!")
        yekun_mebleg += 300
    elif 70 <= imtahan_bali <= 79 :
        print("200 azn teqaudunuz var!!")
        yekun_mebleg += 200
    if lahiye_bali >= 90:
        print("Elave 100 azn qazandiniz tebrikler!!")
        yekun_mebleg += 100

    match telebe_kateqoriyaniz:
        case 'bachelor':
            print("0 azn")
            yekun_mebleg += 0
        case 'master' :
            print("Elave 100 azn")
            yekun_mebleg += 100
        case 'pdh' :
            print("Elave 200 azn")
            yekun_mebleg += 200
    print(f'yekun balansiniz: {yekun_mebleg}')
except Exception as ee:
    print(ee)
    print("SEHV MELUMAT DAXIL OLDU!!")"""


"""a = int(input("reqem daxil edin: "))
result = 1
while a > 0:
    result *= a
    a -= 1
print(result)"""

"""tek = 0 
cut = 0
for i in range(101):
    if i % 2 == 0 :
        cut += i
    else :
        tek += i 
print(tek)
print(cut)"""

from random import randint

""" 
for j in range(11):
    number = randint(a=0 , b=100)
    print(number)"""

"""haqq = 3
for i in range(3):
    gelen_reqem = int(input("Reqem daxil edin: "))
    number = randint(a=0 , b=3)
    if gelen_reqem != number:
        haqq -= 1
        print(f"texmininiz duzgun deyil zehmet olmasa yeniden daxil edin qalan haqq sayiniz: {haqq} random reqem ise {number}")
    else:
        print(f"duzgun texmin etdiniz tebrikler!!")"""

"""try:
    sifaris_meblegi = int(input("Sifarisin meblegini daxil edin: "))
    musteri_hesabinin_gunluyu = int(input("isdifadeci nece gundur bu hesabdadir: "))
    son_24saatdaki_sifaris_sayi = int(input("son 24 saatda nece mehsul alinib: "))
    ugursuz_odenis_cehdleri = int(input("Odenis cehdleri: "))
    odenisin_tesdiqi_tesdiqlenmemesi = input("Odenis tesdiqlenib? (yes/no): ").lower()

    if odenisin_tesdiqi_tesdiqlenmemesi == 'no':
        print("REJECTED!!")

    elif ugursuz_odenis_cehdleri > 5:
        print("TEMPORARILY BLOCKED!")

    elif musteri_hesabinin_gunluyu < 7 and sifaris_meblegi > 1000:
        print("UNDER REVIEW!!")

    elif son_24saatdaki_sifaris_sayi > 10:
        print("UNDER REVIEW!!")

    else:
        print("APPROVED!!")

except ValueError as ee:
    print(ee)
    print("melumat girisinde xeta bas verdi! ")"""

"""
balans = 500
for cehd in range(1, 4):
    username = input("adinizi daxil edin: ")
    try:
        PIN = int(input("Kodunuzu daxil edin: "))
    except ValueError:
        print("PIN yalniz reqemlerden ibaret olmalidir")
        continue

    if username == 'elton' and PIN == 1234:
        print("Duzgun daxil oldunuz hesabiniza")

        while True:
            try:
                islem_novu = int(input("1 - balans, 2 - pul cixar, 3 - pul yatir, 4 - cixis: "))
            except ValueError:
                print("zehmet olmasa reqem daxil edin")
                continue

            match islem_novu:
                case 1:
                    print(f'balansiniz: {balans}')
                case 2:
                    try:
                        mebleg = int(input("ne qeder pul cixartmaq isdeyirsiniz? "))
                    except ValueError:
                        print("duzgun reqem daxil edin")
                        continue
                    if mebleg <= 0 or mebleg > balans:
                        print("mebleg yanlisdir ve ya balans kifayet deyil")
                    elif mebleg % 20 != 0:
                        print("yalniz 20-ye bolunen mebleg cixara bilersiniz")
                    else:
                        balans -= mebleg
                        print(f'balansiniz: {balans}')
                case 3:
                    try:
                        mebleg = int(input("ne qeder pul yatirmaq isdeyirsiniz? "))
                    except ValueError:
                        print("duzgun reqem daxil edin")
                        continue
                    if mebleg <= 0:
                        print("duzgun reqem daxil edin")
                    else:
                        balans += mebleg
                        print(f'balansiniz: {balans}')
                case 4:
                    print("cixis")
                    break
                case _:
                    print("yanlis secim")

        break 

    else:
        print(f'melumatlar yanlisdir, qalan haqq: {3 - cehd}')

else:
    print("3 cehd bitdi, kart bloklandi")
"""

