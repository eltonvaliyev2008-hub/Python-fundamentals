from random import randint
import string
import time
import tracemalloc

"""lst_1 = [randint(a=5 , b = 100) for _ in range(10)]
print(lst_1)"""


"""lst = [i for i in range(101) if i % 2 == 0]
print(lst)"""

fruits = [
    "Apple", "Banana", "Orange", "Mango", "Pineapple",
    "Strawberry", "Grapes", "Watermelon", "Peach", "Cherry",
    "Papaya", "Kiwi", "Blueberry", "Raspberry", "Guava",
    "Pomegranate", "Lemon", "Apricot", "Fig", "Pear"
]

"""lst = [meyve for meyve in fruits if 'a' in meyve.lower()]
print(lst)"""

"""lst = [True if 'n' in meyve.lower() else False for meyve in fruits]
print(lst)"""

"""lst_1 = [randint(a=-100 , b = 100) for _ in range(1000)]
cut_reqemler = filter(lambda x: x > 0 and x % 2 == 0, lst_1)
print(list(cut_reqemler))"""

"""isciler = [
    ("Əli", "developer", 3200),
    ("Leyla", "tester", 1800),
    ("Orxan", "developer", 4100),
    ("Nigar", "manager", 5000),
    ("Rəşad", "tester", 2100),
    ("Aysel", "developer", 2700),
]
"""
"""for ad , ixtisas , maas in isciler:
    if maas > 2500:
        print(ad , ixtisas)"""

"""lst = list(filter(lambda j : j[2] > 2500 , isciler))
print(lst)"""

"""liste = [ad for ad , ixtisas , maas in isciler if 'developer' in ixtisas]
print(liste)"""

"""en_yuksek = max(isciler , key=lambda isci : isci[2])
print(en_yuksek)"""

"""en_yuksek = isciler[0]
for isci in isciler:
    if isci[2] > en_yuksek[2]:
        en_yuksek = isci
print(en_yuksek)"""

"""s = "  H3llo W0rld!!! 2026  ".strip().lower()
sozel_ifademiz = ''
result = 0
for j in s:
    if j.isalpha():
        sozel_ifademiz += j
        
    elif j.isdigit() :
        result += int(j)
        

herf_sayi = sum(1 for j in s if j.isalpha())
reqem_sayi = sum(1 for k in s if k.isdigit())
diger_herfler = sum(1 for a in s if not a.isdigit() and not a.isalpha())
print(herf_sayi)
print(diger_herfler)
print(reqem_sayi)"""

"""ededler = [1,2,3,4,5,6,7,8,9,10]
lst_1 = [eded ** 2 if eded % 2 == 0 else eded for eded in ededler]
print(lst_1)"""
"""
sozler = ["armud", "fig", "alma", "banan", "nar", "heyva"]"""

"""sait_secimi = list(filter(lambda s : s.startswith(('a', 'e', 'i', 'o', 'u', 'ə')) ,sozler))
print(sait_secimi)
"""
"""artan = sorted(sozler , key=lambda s : len(s))
print(artan)

azalan = sorted(sozler , key= lambda s: (-len(s) , s))
print(azalan)"""

"""sozler = ["armud", "fig", "alma"]

#! sorted: orijinal qalır
yeni = sorted(sozler, key=len)
print(yeni)    # ['fig', 'alma', 'armud']
print(sozler)  # ['armud', 'fig', 'alma']  <- dəyişməyib

#! .sort(): orijinal dəyişir
netice = sozler.sort(key=len)
print(sozler)  # ['fig', 'alma', 'armud']  <- dəyişib
print(netice)  # None"""

"""matris = [
    [1, 2, 3], 
    [4, 5, 6], 
    [7, 8, 9]]

netice = []
for i in range(len(matris[0])):
    for j in range(len(matris[0])):
        netice.append(matris[i][j])
print(netice)

result = [matris[i][j] for i in range(len(matris[0])) for j in range(len(matris[0]))]
print(result)

result_1 = [matris[i][j] * 2 for i in range(len(matris[0])) for j in range(len(matris[0]))]
print(result_1)

result_2 = [[matris[j][i]  for i in range(len(matris[0])) for j in range(len(matris[0]))]]
print(result_2)

cem = 0 
for i in range(len(matris[0])):
    cem += matris[i][i]
print(cem)

"""
"""n = 10

def cut_ededler(n):
    for i in range(1, n + 1):
        if i % 2 == 0:
            yield i

# 2. Generator expression
cut_gen = (i for i in range(1, n + 1) if i % 2 == 0)

# 3. next() ilə 3 element, sonra for ilə gəzmək
g = cut_ededler(n)
print(next(g))   # 2
print(next(g))   # 4
print(next(g))   # 6

for x in g:
    print(x)     # 8, 10 (qalanlar)

# 4. İkinci dəfə gəzmək
for x in g:
    print(x)     # heç nə çıxmır

print(list(g))   # []"""

"""

n = 1000
matris = [[j for j in range(n)] for i in range(n)]

tracemalloc.start()
bas = time.perf_counter()

netice = []
for i in range(len(matris)):
    for j in range(len(matris[0])):
        netice.append(matris[i][j])
son = time.perf_counter()
cari , pik = tracemalloc.get_traced_memory()
tracemalloc.stop()
print(f"dovr: vaxt={son - bas:.4f} san, cari={cari/1024/1024:.2f} MB, pik={pik/1024/1024:.2f} MB")

tracemalloc.start()
vaxt_basladi  = time.perf_counter()
result = [matris[i][j] for i in range(len(matris)) for j in range(len(matris[0]))]
vaxt_bitdi = time.perf_counter()
cari , pik = tracemalloc.get_traced_memory()
tracemalloc.stop()
print(f"comp: vaxt={vaxt_bitdi - vaxt_basladi:.4f} san, cari={cari/1024/1024:.2f} MB, pik={pik/1024/1024:.2f} MB")"""



"""n = 1000
matris = [[j for j in range(n)] for i in range(n)]

bas = time.perf_counter()
netice = []
for i in range(len(matris)):
    for j in range(len(matris[0])):
        netice.append(matris[i][j])
print("dovr:", time.perf_counter() - bas)

bas = time.perf_counter()
result = [matris[i][j] for i in range(len(matris)) for j in range(len(matris[0]))]
print("comp:", time.perf_counter() - bas)"""

"""

parol = input("Parol daxil et: ")

uzun = len(parol) >= 16
boyuk = any(c.isupper() for c in parol)
kicik = any(c.islower() for c in parol)
reqem = any(c.isdigit() for c in parol)
durgu = any(c in string.punctuation for c in parol)

if uzun and boyuk and kicik and reqem and durgu:
    print("Password is valid")
else:
    print("Password is invalid")"""


"""lst = ["3","x" ,"7", "","12"]
netice = list(filter(lambda x : x.isdigit() , lst))

result = list(map(int,netice))
print(result)
cem = 0
for i in result :
    cem += i
print(cem) """

"""ad = ["elton","melek","esref"]
qiymet = [23,99,1]

zipped = list(zip(ad , qiymet))
print(zipped)
netice = list(filter(lambda j : j[1] > 50 , zipped))
print(netice)"""

"""sözler = ["salam dünya","men python oxuyuram","ok"]
a = list(map(lambda j : len(j.split()) , sözler))
print(a)"""

"""a = [1, 2, 3]
b = [10, 20, 30]
c = [100, 200, 300]
"""
#! map + zip + lambda ile hellidir.
"""zipped = list(zip(a,b,c))
netice = list(map(lambda e: sum(e) , zipped))
print(netice)
print(zipped)"""

#? zip + list comprehension ile helli.
"""zipped = list(zip(a,b,c)) 
result = [a + b + c for a , b , c in zipped]
print(result)"""

"""products = [
    ['name', 'boxing gloves', 'price', 59.99, 'stock', 5],
    ['name', 'punching bags', 'price', 159.99, 'stock', 15],
    ['name', 'handwrap', 'price', 19.99, 'stock', 0],
]
"""
"""netice = list(filter(lambda x : x[5] > 0 , products))
print(netice)"""

"""data = {"Əli": "050-111-22-33"}

while True:
    try:
        menyu = input(
            'Menyu: 1-Əlavə et, 2-Axtar, 3-Sil, 4-Hamısına bax, 5-Çıxış. : '
            )
    except ValueError as ee:
        print(ee)
        print('seciminizi duzgun edin')
        continue

    match menyu:
        case '1' :
            ad = input("adiniz nedir: ").strip().capitalize()

            if ad in data:
                cavab = input("Artiq var, yenilensin? (b/x): ")
                if cavab != 'b':
                    continue
            elaqe = input('nomrenizi daxil edin: ')
            data[ad] = elaqe
            print(data)
        case '2':
            ad = input("adiniz nedir: ")

            if ad in data.keys():
                print(f"{ad}: {data[ad]}")
            else:
                print("Tapilmadi")
            
        case '3':
            ad = input("adiniz nedir: ")
            if ad == '':
                print('ad daxil edin zehmet olmasa')
                continue
            if ad in data:
                del data[ad]
            print(data)
        case '4':
            print(data)
        case '5':
            print('cixis baslanilir gozleyin...')
            break
        case _:
            print("Seciminizi duzgun edin")
"""

"""sebet = []

while True:
    print("\n1-Əlavə et, 2-Sil, 3-Səbətə bax, 4-Yekun və ödəniş, 5-Çıxış")
    secim = input("Seçim: ").strip()

    match secim:
        case '1':
            ad = input('mehsulun adi: ').strip().capitalize()
            if ad == '':
                print('ad bos ola bilmez')
                continue
            try:
                qiymet = float(input('qiymet daxil edin:  '))
                say = int(input("say: "))
            except ValueError as ee:
                print('duzgun daxil olun')
                print(ee)
                continue
            if qiymet <= 0 or say <= 0:
                print("Qiymət və say müsbət olmalıdır")
                continue

            for i , (a , q , s) in enumerate(sebet):
                if a == ad:
                    sebet[i] = (a , q , s+say)
                    print(f"{ad} sayı artırıldı: {s + say}")
                    break
            else:
                sebet.append((ad , qiymet , say))
                print(f"{ad} əlavə olundu")
        case '2':
            ad = input('mehsulun adi: ').strip().capitalize()
            for i , mehsul in enumerate(sebet):
                if mehsul[0] == ad:
                    sebet.pop(i)
                    print(f"{ad} silindi")
                    break
            else:
                print("Məhsul tapılmadı")

        case '3':
            if len(sebet) == 0:
                print("Səbət boşdur")
            else:
                for i, (a, q, s) in enumerate(sebet, 1):
                    print(f"{i}. {a:<10} {q:>8.2f} x {s:<3} = {q * s:>9.2f}")

        case "4":
            if len(sebet) == 0:
                print("Səbət boşdur")
                continue

            cem = sum(q * s for a, q, s in sebet)
            en_bahali = max(sebet, key=lambda m: m[1])
            bahalar = list(filter(lambda m: m[1] > 50, sebet))

            print(f"Ümumi məbləğ: {cem:.2f}")
            print(f"Ən bahalı məhsul: {en_bahali[0]} ({en_bahali[1]:.2f})")
            print("Qiyməti 50-dən çox olanlar:",[m[0] for m in bahalar] if bahalar else "yoxdur")

            if cem > 100:
                if cem > 200:
                    endirim_faiz = 10
                else:
                    endirim_faiz = 5
            else:
                endirim_faiz = 0

            endirim = cem * endirim_faiz / 100
            yekun = cem - endirim
            print(f"Endirim: {endirim_faiz}% ({endirim:.2f})")
            print(f"Ödəniləcək: {yekun:.2f}")

      
            odenilen = 0.0
            while odenilen < yekun:
                try:
                    pul = float(input("Pul verin: "))
                except ValueError:
                    print("Rəqəm daxil edin")
                    continue
                if pul <= 0:
                    print("Müsbət məbləğ daxil edin")
                    continue
                odenilen += pul
                if odenilen < yekun:
                    print(f"Çatışmayan məbləğ: {yekun - odenilen:.2f}")

            print(f"Ödəniş tamamdır. Qalıq: {odenilen - yekun:.2f}")
            sebet = []   

        case "5":
            print("Çıxış")
            break

        case _:
            print("Belə bənd yoxdur, 1-5 arası seçin")"""

"""adlar = ["Aysel", "Murad", "Nigar", "Orxan"]
qiymetler = [[90, 85, 70], [50, 60, 45], [100, 95, 98], [30, 55, 40]]

orta = list(map(lambda x: sum(x) / len(x) , qiymetler))
print(orta)

zipped = dict(zip(adlar , orta))
print(zipped)

ortalama = sorted(zipped.items() , key=lambda x : (-x[1], x[0]))
print(ortalama)

hamisi_kecen  = [ad for ad , qiymet in zip(adlar , qiymetler) if all(q >= 50 for q in qiymet)]
print(hamisi_kecen)

yuksek = [ad for ad, ql in zip(adlar, qiymetler) if any(q >= 95 for q in ql)]
print(yuksek)"""

"""hesablar = {
    "1234": {"ad": "Elton", "balans": 500.0, "tarixce": [], "bloklu": False},
    "5678": {"ad": "Leyla", "balans": 1200.0, "tarixce": [], "bloklu": False},
    "9999": {"ad": "Orxan", "balans": 50.0, "tarixce": [], "bloklu": False},
}

def mebleg_al(mesaj):
    try:
        mebleg = float(input(mesaj))
    except ValueError as ee:
        print(ee)
        print("Reqem daxil edin")
        return None

    if mebleg <= 0:
        print('mebleg musbet olmalidir')
        return None
    return mebleg


def tarixce_elave_et(hesab, nov, mebleg):

    hesab["tarixce"].append((nov, mebleg, hesab["balans"]))



def giris(hesablar: dict):
    for i in range(3):
        ad = input("Ad: ").strip()
        pin = input("PIN: ").strip()

        if pin in hesablar.keys() and hesablar[pin]["ad"] == ad:
            if hesablar[pin]['bloklu']:
                print("Hesab bloklanıb")
                return None
            print("ugurla daxil oldunuz")
            return pin
        print(f"Səhv məlumat. Qalan hüquq: {2 - i}")

    for pin, h in hesablar.items():
        if h['ad'] == ad:
            h['bloklu'] = True
            print("Hesab bloklandı")
            break
    return None



def balans_goster(hesab: dict):             
    for i in range(3):
            ad = input("Ad: ").strip()
            pin = input("PIN: ").strip()

            if pin in hesablar.keys() and hesablar[pin]["ad"] == ad:
                return hesablar[pin]['balans']
            print(f"Səhv məlumat. Qalan hüquq: {2 - i}")
    return None


def pul_cixar(hesab):
    mebleg = mebleg_al("Çıxarılacaq məbləğ: ")
    if mebleg is None:
        return
    if mebleg % 20 != 0:
        print("Məbləğ 20-yə bölünməlidir")
    elif mebleg > hesab["balans"]:
        print("Balans kifayət deyil")
    else:
        hesab["balans"] -= mebleg
        tarixce_elave_et(hesab, "çıxarma", mebleg)
        print(f"Pul çıxarıldı. Balans: {hesab['balans']:.2f}")



def pul_yatir(hesab):
    mebleg = mebleg_al("Yatırılacaq məbləğ: ")
    if mebleg is None:
        return
    hesab["balans"] += mebleg
    tarixce_elave_et(hesab, "yatırma", mebleg)
    print(f"Pul yatırıldı. Balans: {hesab['balans']:.2f}")


def koc_ur(pin, hesablar):
    alici_pin = input("Alıcının PIN-i: ").strip()


    if alici_pin not in hesablar:
        print("Belə hesab yoxdur")
        return
    if alici_pin == pin:
        print("Özünüzə köçürə bilməzsiniz")
        return
    if hesablar[alici_pin]["bloklu"]:
        print("Alıcının hesabı bloklanıb")
        return

    mebleg = mebleg_al("Köçürüləcək məbləğ: ")
    if mebleg is None:
        return
    if mebleg > hesablar[pin]["balans"]:
        print("Balans kifayət deyil")
        return


    hesablar[pin]["balans"] -= mebleg
    hesablar[alici_pin]["balans"] += mebleg
    tarixce_elave_et(hesablar[pin], "köçürmə", mebleg)
    tarixce_elave_et(hesablar[alici_pin], "daxilolma", mebleg)
    print(f"Köçürüldü. Balans: {hesablar[pin]['balans']:.2f}")


def tarixce_goster(hesab):
    if not hesab["tarixce"]:
        print("Tarixçə boşdur")
        return
    for i, (nov, mebleg, balans) in enumerate(hesab["tarixce"][-5:], 1):
        print(f"{i}. {nov:<10} {mebleg:>8.2f} → {balans:.2f}")


def menyu(pin, hesablar):
    hesab = hesablar[pin]
    while True:
        emeliyat = input("1-Balans, 2-Pul çıxar, 3-Pul yatır, 4-Köçür, 5-Tarixçə, 6-Çıxış: ").strip()

        match emeliyat:
            case '1':
                balans_goster(hesab)
            case '2':
                pul_cixar(hesab)
            case '3':
                pul_yatir(hesab)
            case '4':
                koc_ur(pin, hesablar)
            case '5':
                tarixce_goster(hesab)
            case '6':
                print("Çıxış")
                break
            case _:
                print("Belə bənd yoxdur, 1-6 arası seçin")

def main():
    pin = giris(hesablar)
    if pin is not None:
        menyu(pin, hesablar)
    else:
        print("Giriş alınmadı")
main()"""


"""meyve = ["alma", "armud", "nar"]
# a)
meyve.append('banan')
# b)
meyve.insert(1 , 'heyva')
# c) 
meyve.remove('nar')
# d)
meyve.pop(-1)
# e)
meyve[0] = "gilas"
print(meyve)

s = {1, 2, 3}
s.add([1,2])
print(s)"""

"""print({1, 1.0, True})
print(len({(1, 2), (2, 1), (1, 2)}))
print({"a": 1, "a": 2})
t = ([1, 2], 3); t[0].append(9); print(t)
d = {"a": 1}; d2 = d; d2["b"] = 2; print(d)
print(any([]), all([]))
print(list({3, 1, 2}))
print(len({}) , type({}), type(set()))"""


"""stok = {
    "alma": {"qiymet": 2.5,  "say": 10},
    "armud": {"qiymet": 3.0,  "say": 8},
    "banan": {"qiymet": 4.2,  "say": 15},
    "nar": {"qiymet": 5.5,  "say": 0},
    "uzum": {"qiymet": 6.0,  "say": 12},
    "heyva": {"qiymet": 3.8,  "say": 5},
    "gilas": {"qiymet": 9.5,  "say": 3},
    "portagal": {"qiymet": 3.2,  "say": 20},
}

# ən azı bir dəfə satılmış məhsulların adları
satilanlar = {"alma", "banan", "uzum", "portagal"}

# hər satış: (ad, say, cəm)
satis_tarixcesi = [
    ("alma", 3, 7.5),
    ("banan", 5, 21.0),
    ("uzum", 2, 12.0),
    ("alma", 2, 5.0),
    ("portagal", 10, 32.0),
]

while True:
    emeliyat = input("1:mehsul elave et ," \
    " 2: mehsul sat , 3: stokda olanlari gosder , " \
    "4: satilmamis mallar , 5: umumi gelir , " \
    "6: bahali mehsullar , 7 : cixis: ")

    match emeliyat:
        case '1' :
            mehsul_adi = input("mehsul nedir: ")
            if mehsul_adi == "":
                print('zehmet olmasa mehsul daxil edin')
            else:
                try:
                    if mehsul_adi in stok.keys():
                        say = int(input("Neçə ədəd əlavə olunsun: "))
                        stok[mehsul_adi]["say"] += say
                    else :
                        qiymet = float(input("Qiymət: "))
                        say = int(input("Say: "))
                        stok[mehsul_adi] = {'qiymet' : qiymet , 'say':say}
                except ValueError as ee:
                    print(ee)
                    print("Say və qiymət rəqəm olmalıdır!")
        case '2' :
            try:
                mehsul_ad = input("hansi mehsul isdeyirsiniz: ")
                sayi = int(input("say girin: "))
            except ValueError as er:
                print(er)
                print("duzgun melumat daxil edin.")
            else:
                if mehsul_ad in stok:
                    print(f'stokda mehsulunuz var: {mehsul_ad}')
                    if sayi > [mehsul_ad]['say']:
                        print('stokumuzda kifayet qeder mehsul yoxdur')
                    else:
                        [mehsul_ad]['say'] -= sayi
                        cem = sayi * stok[mehsul_ad]["qiymet"]
                        satilanlar.add(mehsul_adi)
                        satis_tarixcesi.append((mehsul_ad , sayi , cem))
                        print(f"Satıldı: {say} {mehsul_ad}, cəm: {cem}")
        case '3' :
            print("Stokda olan məhsullar:")
            for ad, melumat in stok.items():
                veziyet = "VAR" if melumat['say'] > 0 else "TUKENIB"
                print(f"{ad.ljust(10)} qiymət: {melumat['qiymet']}  say: {melumat['say']}  {veziyyet}")        case '4' :
            print(set(stok) - satilanlar)
        case '5' :
            netice = sum(list(map(lambda a: a[2], satis_tarixcesi)))
            print(netice)
        case '6' :
            try:
                qiymet_daxil = float(input("qiymet daxil edin: "))
                n_boyuk = list(filter(lambda j: j[1]['qiymet'] > qiymet_daxil , stok.items()))
                print(n_boyuk)
            except ValueError as tt:
                print(tt)
                print("Melumati duzgun girin.!")
        case '7' :
            print('cixis baslanilir gozleyin...')
            break
"""

"""jurnal = {
    "Elton": {"riyaziyyat": 90, "fizika": 75},
    "Melek": {"riyaziyyat": 85, "fizika": 92, "kimya": 78},
    "Esref": {"riyaziyyat": 45, "kimya": 52},
    "Leyla": {"fizika": 65, "kimya": 88},
    "Murad": {"riyaziyyat": 55, "fizika": 48, "kimya": 40},
}

fenn_secenler = {
    "riyaziyyat": {"Elton", "Melek", "Esref", "Murad"},
    "fizika": {"Elton", "Melek", "Leyla", "Murad"},
    "kimya": {"Melek", "Esref", "Leyla", "Murad"},
}

kecid_bali = 50
orta_ballar = list(map(lambda k: (k[0], sum(k[1].values()) / len(k[1])), jurnal.items()))
while True:
    emeliyat_nov = input("emeliyat girin: ")
    match emeliyat_nov:
        case '1':
            netice = list(map(lambda k :  (k[0], sum(k[1].values()) / len(k[1]))  , jurnal.items()))
            for ad, orta in netice:
                print(f"{ad.ljust(5)} {orta:>6.2f}")
        case '2':
            for ad, fennler in jurnal.items():
                hisseler = []
                for fenn, bal in fennler.items():
                    if bal >= 90:
                        herf = "A"
                    elif bal >= 80:
                        herf = "B"
                    elif bal >= 70:
                        herf = "C"
                    elif bal >= 60:
                        herf = "D"
                    elif bal >= 50:
                        herf = "E"
                    else:
                        herf = "F"
                    hisseler.append(f"{fenn} {bal} ({herf})")
                print(f"{ad}: " + ", ".join(hisseler))
        case '3':
            kecenler = list(filter(lambda t: t[1] >= kecid_bali, orta_ballar))
            kesilenler = list(filter(lambda t: t[1] < kecid_bali, orta_ballar))
            print("Keçənlər:")
            for ad, orta in kecenler:
                print(f"{ad.ljust(10)} {orta:>6.2f}")

            print("Kəsilənlər:")
            for ad, orta in kesilenler:
                print(f"{ad.ljust(10)} {orta:>6.2f}")
        case '4':
            for fenn, telebeler in fenn_secenler.items():
                en_yaxsi = max(telebeler, key=lambda ad: jurnal[ad][fenn])
                print(f"{fenn.ljust(12)} {en_yaxsi.ljust(10)} {jurnal[en_yaxsi][fenn]}")
        case '5':
            ad = input("Tələbə adı: ")
            try:
                for fenn, bal in jurnal[ad].items():
                    print(f"{fenn.ljust(12)} {bal}")
            except KeyError:
                print("Belə tələbə yoxdur")
        case '6':
            ikisini = fenn_secenler["riyaziyyat"] & fenn_secenler["fizika"]
            print(ikisini)
        case '7':
            biri = fenn_secenler["riyaziyyat"] ^ fenn_secenler["fizika"]
            print(biri)
        case '0':
            print("cixis")
            break
        case _:
            print("duzgun reqem daxil edin")"""

"""
a = {"x": 1, "y": 2, "z": 3}
b = {"y": 2, "z": 4, "w": 5}
# a) uzun yol big o su n kvadratidir 
netice = []
for c in a.keys():
    for d in b.keys():
        if c == d :
            netice.append(c)
print(netice)

# a) 2 ci yolu
print(a.keys() & b.keys())

# a) 3 cu yolu
netice = [k for k in a if k in b]
print(netice) 

# a) 4cu yolu 
print(set(a) & set(b))

# b)
result = []
for k , j in a.items():
    for l , q in b.items():
        if k == l and j == q :
            result.append({k : q})
print(result)

# b) 2 ci yolu
print(a.items() & b.items()) 

# c)
result_1 = []
for c in a:
    if c not in b:
        result_1.append(c)
print(result_1)"""

"""
elton = {"Inception", "Matrix", "Joker"}
melek = {"Matrix", "Titanic", "Joker", "Avatar"}

# a) 
result = elton & melek
print(result)

# b)
result = elton ^ melek
print(result)

# c)
result = elton - melek
print(result)

# d)
result = elton | melek
print(result)  
print(len(result))"""


"""d = {"a": 1, "b": 2, "c": 1}
ters = {}
for k, v in d.items():
    ters.setdefault(v, []).append(k)
print(ters)"""

"""d = {"a": 1, "b": 2, "c": 1}
ters = {}
for k, v in d.items():
    if v not in ters:
        ters[v] = []
    ters[v].append(k)
print(ters)"""

"""siyahi = [3, 5, 3, 8, 5, 5, 1, 8]"""
# a)
"""netice = []
en_son = []
for siyah in siyahi:
    if siyah not in netice :
        netice.append(siyah)
    elif siyah in netice and siyah not in en_son:
        en_son.append(siyah)
print(en_son)"""

"""# b)
siyahi = [3, 5, 3, 8, 5, 5, 1, 8]
netice = []
silinen = []
for a in siyahi:
    if a in silinen:
        continue
    if a not in netice:
        netice.append(a)
    else:
        netice.remove(a)
        silinen.append(a)
print(netice)"""

"""reqemler = [3, 5, 3, 8, 5, 5, 1, 8]
netice = {}
sayi = 1
for reqem in reqemler:
    if reqem in netice:
        netice[reqem] = netice[reqem] + 1
    else :
        netice[reqem] = 1
print(netice)"""

"""adlar = ["Elton", "Melek", "Esref"]
ballar = [85, 92, 85]

zipped = dict(zip(adlar , ballar))
print(zipped)
qrup = {}
for ad , bal in zipped.items():
    qrup.setdefault(bal , []).append(ad)
print(qrup)

result = []
for qiymet in zipped.values():
    if qiymet not in result:
        result.append(qiymet)
print(len(result))
"""

"""sozler = ["listen", "silent", "enlist", "google", "gogole", "cat", "act"]
netice = {}
for j in sozler:
    acar = "".join(sorted(j))
    if acar not in netice:
        netice[acar] = []
    netice[acar].append(j)
print(netice)
"""

"""sinif = {
    "Elton": {"riyaziyyat", "fizika"},
    "Melek": {"fizika", "kimya"},
    "Esref": {"riyaziyyat", "kimya", "biologiya"},
}
netice = set()
for fenn in sinif.values():
    netice.update(fenn)
print(netice)

ortaq = set.intersection(*sinif.values())
print(ortaq)
ortaq = sinif["Elton"] & sinif["Melek"] & sinif["Esref"]
print(ortaq)
"""
"""
products = [
    {'name': 'Lenovo X1 Carbon', 'price': 110.000},
    {'name': 'Lenovo Thinkpad', 'price': 89.000},
    {'name': 'Macbook Pro', 'price': 250.000},
    {'name': 'Macbook Air', 'price': 125.000},
    {'name': 'Asus Zenbook', 'price': 150.000},
    {'name': 'Monster Huma', 'price': 55.000},
]"""

"""total = 0
for product in products:
    total += product.get('price' , 0)
print(total)"""

