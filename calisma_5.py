"""s = {1, 2, 3}
bos = set()        # {} boş dict-dir, boş set üçün set() yaz
set([1, 2, 2, 3])  # {1, 2, 3}  (siyahını təkrarsız edir)
set("salam")       # {'s', 'a', 'l', 'm'}

s = {1, 2, 3}

s.add(4)            # {1, 2, 3, 4}  (bir element)
s.add(2)            # dəyişmir, artıq var
s.update([5, 6])    # {1, 2, 3, 4, 5, 6}  (bir neçə element)

s.remove(6)         # silir, yoxdursa KeyError
s.discard(99)       # silir, yoxdursa xəta VERMİR
s.pop()             # təsadüfi bir elementi silir və qaytarır
s.clear()           # hamısını silir

s = {1, 2, 3}

len(s)        # 3
2 in s        # True  (O(1), siyahıdan çox sürətlidir)
sum(s), min(s), max(s)
sorted(s)     # siyahı qaytarır: [1, 2, 3]


a = {1, 2, 3, 4}
b = {3, 4, 5, 6}

a | b    # və ya a.union(b)  → {1, 2, 3, 4, 5, 6}  (birləşmə)
a & b    # və ya a.intersection(b) → {3, 4}  (kəsişmə)
a - b    # və ya a.difference(b)  → {1, 2}  (yalnız a-da)
a ^ b    # və ya a.symmetric_difference(b) → {1, 2, 5, 6}(ortaq olmayanlar)"""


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

