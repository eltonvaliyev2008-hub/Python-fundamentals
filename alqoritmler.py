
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

"""ededler = [4, 4, 1, 7, 7, 7, 7, 2, 2, 2, 9, 9, 4]

if len(ededler) == 0:
    print(0) 
else:
    onceki = ededler[0]
    cari = 1
    en_uzun = 1
    for eded in ededler[1:]:
        if eded == onceki:
            cari += 1
        else:
            cari = 1

        if cari > en_uzun:
            en_uzun = cari

        onceki = eded
    print(en_uzun)"""

