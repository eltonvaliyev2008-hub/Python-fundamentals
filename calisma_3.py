"""users = ['burak yilmaz' , 'rana nur ceylan' , 'ipek yilmaz' , 'elton veliyev' , 'kerim abdurrahman burak yilmaz']
craft_mail = []
mail = '@outlook.com'
for user in users:
    user_names = user.lower().split(' ')

    mail_adresses = f'{user_names[0]}.{user_names[-1]}{mail}'
    craft_mail.append(mail_adresses)
print(craft_mail)"""
"""

meyve = ["alma", "armud"]

meyve.append("nar")            # sona əlavə edir → ["alma", "armud", "nar"]
meyve.insert(1, "heyva")       # 1-ci indeksə əlavə edir → ["alma", "heyva", "armud", "nar"]
meyve.extend(["gilas", "ərik"])  # başqa siyahını sona birləşdirir
meyve.append(['elton' , 'veliyev'])


x = [10, 20, 30, 20, 40]

x[0]            # 10 (indeks ilə)
x[-1]           # 40 (sondan birinci)
x[1:4]          # [20, 30, 20] (slicing)
len(x)          # 5 (uzunluq)
x.index(20)     # 1 (ilk tapıldığı yerin indeksi)
x.count(20)     # 2 (neçə dəfə var)
30 in x         # True (varmı?)"""

"""x = [10, 20, 30]
x[1] = 99            # [10, 99, 30]
x[0:2] = [1, 2, 3]   # slicing ilə bir neçə elementi dəyişir"""

"""x = [10, 20, 30, 20, 40]

x.remove(20)    # ilk 20-ni silir → [10, 30, 20, 40]
x.pop()         # sonuncunu silir və qaytarır → 40
x.pop(0)        # 0-cı indeksi silir və qaytarır → 10
del x[1]        # indeksə görə silir (qaytarmır)
x.clear()       # hamısını silir → []"""

"""from random import randint

lst_1 = []
lst_2 = []
lst_3 = []

for j in range(11):
    a = randint(a=0 , b=100)
    lst_1.insert(j , a)

    b = randint(a=0 , b=100) 
    lst_2.insert(j , b)

    c = lst_1[j] + lst_2[j]
    lst_3.insert(j , c)
print(lst_1)
print(lst_2)
print(lst_3)"""


"""
fruits = [
    "Apple", "Banana", "Orange", "Mango", "Pineapple",
    "Strawberry", "Grapes", "Watermelon", "Peach", "Cherry",
    "Papaya", "Kiwi", "Blueberry", "Raspberry", "Guava",
    "Pomegranate", "Lemon", "Apricot", ["Fig", "Pear"]
]

print(fruits[2:7])
print(fruits[:3])
print(fruits[1::2])
print(fruits[::4])
print(fruits[::-1])
print(fruits[::-2])
print(fruits[10::-3])
print(fruits[5:10:2])"""

"""qiymetler = [85, 42, 70, 91, 50, 33, 67, 100, 5, 58, 76, 49]

while True:
    try:
        qiymet = int(input("nece bal daxil edirsiniz: "))
        if qiymet == -1 :
            break
        else:
            if 0 <= qiymet <= 100:
                qiymetler.append(qiymet)
                for i , j in enumerate(qiymetler):
                    if j > 50:
                        print(f"{i}. telebe: {j} - kecdi")
                    else :
                        print(f"{i}. telebe: {j} - kesildi")
            else:
                print('qiymeti 0-100 arasi daxil etmediniz.')
    except ValueError as er:
        print("duzgun reqem daxil edin")

ortalama = sum(qiymetler) / len(qiymetler)
maksimum = max(qiymetler)
minimum = min(qiymetler)
print(f"orta: {ortalama} | en yuksek: {maksimum} | en asagi: {minimum}")

count = 0
for i in qiymetler:
    if i > ortalama:
        count += 1
    else:
        count += 0
print(f"orta qiymetden yuksek olanlar: {count} nefer")"""

"""mehsullar = ["Süd", "Çörək", "Pendir", "Yumurta", "Yağ", 
            "Alma", "Armud", "Pomidor", "Xiyar", "Çay"]

while True:
    try:
        menyu_secimi = int(input("1-Əlavə et, 2-Sil, 3-Siyahıya bax, 4-Axtar, 5-Çıxış. : "))
    except ValueError as aa:
        print(aa)
        print('seciminizi dogru daxil edin')
        continue

    match menyu_secimi:
        case 1 :
            elave_edilecek_mehsul = input("Mehsul adini daxil edin: ").capitalize()
            for mehsul in mehsullar:
                if elave_edilecek_mehsul == mehsul:
                    print(f'bu mehsul var: {elave_edilecek_mehsul}')
                    break
            else:
                    mehsullar.append(elave_edilecek_mehsul)
        case 2 :
            silinecek_mehsul = input("hansi mehsulu silmek isdeyirsiniz: ").capitalize()
            for mehsul in mehsullar:
                if silinecek_mehsul == mehsul:
                    mehsullar.remove(mehsul)
                    print("silindi")
                    break
            else:
                print("Mehsul tapilmadi")
        case 3 :
            if len(mehsullar) != 0:
                for i , j in enumerate(mehsullar):
                    print(f'{i} : {j}')
            else:
                print("Siyahi bosdur")
        case 4 :
            axtarilan = input("axdardiginiz mehsul: ").strip().lower()
            say = 0
            for mehsul in mehsullar:
                if axtarilan in mehsul.lower():
                    print(f"tapildi: {mehsul}")
                    say += 1
            if say == 0:
                print("Axdardiginiz mehsul tapilmadi")
        case 5 : 
            print("Cixis")
            break
        case _:
            print("Belə bənd yoxdur, 1-5 arasi secin")"""


"""yerler = [None, "10-AA-123", None, "90-BB-456", None, None, "77-CC-789", None, None, None]

while True:
    try:
        menyu = int(input("1-Maşın park et, 2-Maşın çıxar, 3-Vəziyyətə bax, 4-Çıxış: "))
    except ValueError as ee:
        print(ee)
        print("menyuya sehv melumat daxil etdiniz.")
        continue

    match menyu:
        case 1:
            masinin_nomresi = input("Masininizin nomresini qeyd edin: ").strip().upper()
            if masinin_nomresi == "":
                print("Nomre bos ola bilmez")
                continue
            if masinin_nomresi in yerler:
                print("Bu masin artiq parkingdedir")
                continue

            for j, yer in enumerate(yerler):
                if yer is None:
                    yerler[j] = masinin_nomresi
                    print(f"Masin {j + 1}-ci yere park edildi")
                    break
            else:
                print("Parkinq doludur")

        case 2:
            masinin_nomresi = input("Cixacaq masinin nomresini qeyd edin: ").strip().upper()
            for j, yer in enumerate(yerler):
                if yer == masinin_nomresi:
                    yerler[j] = None
                    print(f"Masin {j + 1}-ci yerden cixdi")
                    break
            else:
                print("Masin tapilmadi")

        case 3:
            bos = 0
            dolu = 0
            for j, yer in enumerate(yerler, 1):
                if yer is None:
                    print(f"{j}. Bos")
                    bos += 1
                else:
                    print(f"{j}. {yer}")
                    dolu += 1
            print(f"Bos yer: {bos}, dolu yer: {dolu}")

        case 4:
            print("Cixis")
            break

        case _:
            print("Belə bənd yoxdur, 1-4 arasi secin")

print(yerler)"""

"""sozler_lugeti = []
sozler = input('sozu daxil edin: ').strip().lower()
while sozler != '':
    sozler_lugeti.append(sozler)

    for soz in sozler_lugeti:
        netice = soz.split()

        soz_sayi = len(netice)  
        en_uzun_soz = netice[0]      
        en_qisa_soz = netice[0]      

        for i, result in enumerate(netice):
            if len(result) > len(en_uzun_soz):
                en_uzun_soz = result
            if len(result) < len(en_qisa_soz):
                en_qisa_soz = result

        print(f"Umumi soz sayi: {soz_sayi}")
        print(f"En uzun soz: {en_uzun_soz} ({len(en_uzun_soz)} herf)")
        print(f"En qisa soz: {en_qisa_soz} ({len(en_qisa_soz)} herf)")

    unikal = []
    saylar = []


    # bu daha gec isleyir optimal deyil 
    #for soz in netice:
        #for i , j in enumerate(netice):
            #if j == soz:
                #saylar[i] += 1
                #break        
            #else:
                #unikal.append(soz)
                #saylar.append(1)
    
    for soz in netice:
        if soz in unikal:
            i = unikal.index(soz)    
            saylar[i] += 1          
        else:
            unikal.append(soz)      
            saylar.append(1)        

    print(unikal)
    print(saylar)
    break"""


"""ededler = [14, 7, 22, 9, 30, 5, 18, 11, 46, 3, 8, 27]
result = 0

for i in ededler:
    if i % 2 == 0:
        result += i

print(result)"""

"""ededler = [17, 42, 8, 42, 35, 12, 29, 35, 3]
en_boyuk = ededler[0]
en_boyukden_1_kicik = ededler[0]
for i in ededler:
    if i > en_boyuk:
        en_boyuk = i

for j in ededler:
    if j < en_boyuk:
        if j > en_boyukden_1_kicik:
            en_boyukden_1_kicik = j

print(en_boyukden_1_kicik)
print(en_boyuk)"""

"""soz = input("anaqram yoxlamasi soz daxil edin: ").lower().replace(" ", "")

palindrom = soz[::-1]
if palindrom == soz:
    print(True)
else:
    print(False)"""

#menim fikrim
"""a = int(input("eded daxil edin: "))
count = 2

if a < 2:
    is_sade = False
else:
    is_sade = True
    
    while count < a :
        if a % count != 0:
            is_sade = False
            count += 1
        else :
            is_sade = False
            break

if is_sade:
    print(f'{a} sade ededdir')
else:
    print(f'{a} sade eded deyil')"""



"""a = int(input("eded daxil edin: "))

if a < 2:
    is_sade = False
else:
    is_sade = True
    count = 2
    while count * count <= a:
        if a % count == 0:
            is_sade = False
            break
        count += 1

if is_sade:
    print(f'{a} sade ededdir')
else:
    print(f'{a} sade eded deyil')"""

"""n = int(input("fibonacci ne qeder tapmaq isdeyirsiniz gosderin: "))
fibbonacci = [0, 1]

for j in range(2 , n):
    result = fibbonacci[j - 1] + fibbonacci[j - 2]
    fibbonacci.append(result)

print(fibbonacci)"""


"""ededler = [4, 9, 2, 9, 7, 4, 1, 9, 5, 2, 8, 4]

gorulenler = []
tekrarlar = []

for eded in ededler:
    if eded in gorulenler:
        if eded not in tekrarlar:
            tekrarlar.append(eded)
    else:
        gorulenler.append(eded)

print(tekrarlar)"""


"""ededler = [10, 20, 30, 40, 50, 60, 70]
k = 3 
uzunluq = len(ededler) - k
a = ededler.copy()

for j in range(uzunluq):
    ededler[j] = ededler[k + j]

for j in range(k): 
    ededler[uzunluq + j] = a[j]

print(ededler)"""

"""ededler = [0, 5, 0, 8, 3, 0, 0, 12, 7, 0]
sifir_sayi = 0
netice = []

for eded in ededler:
    if eded == 0:
        sifir_sayi += 1
    else:
        netice.append(eded)

for j in range(sifir_sayi):
    netice.append(0)
    
print(netice)"""

