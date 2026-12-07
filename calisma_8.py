"""def salamla(ad, seher="Bakı"):
    return f"Salam {ad}, {seher}dan!"

print(salamla("Elton"))                       
print(salamla("Elton", "Paris"))              
print(salamla(seher="Amerika", ad="Melek")) """


"""def statistika(*args) -> tuple:
    if args == ():
        return (0, 0)
    else:
        a = sum(args) / len(args) 
        return sum(args) , a
    
print(statistika(1 , 2 , 3 , 4))
print(statistika())"""

"""def profil(**kwargs) -> dict:
    setirler = []
    for acar , deyer in kwargs.items():
        setirler.append(f'{acar}: {deyer}')
    return '\n'.join(setirler)

print(profil(ad="Elton", yas=25, seher="Bakı"))
print(repr(profil())) """

"""def fayla_yaz(fayl_adi , *setirler):
    with open(file=fayl_adi , mode='w' , encoding='utf-8') as fayl:
        for setir in setirler:
            fayl.write(setir + "\n")
    return len(setirler)

print(fayla_yaz("test.txt", "birinci", "ikinci", "ucuncu")) 
print(fayla_yaz("bos.txt")) """

"""def fayldan_oxu(fayl_adi):
    try:
        with open(fayl_adi , mode='r' , encoding="utf_8") as fayl:
            return [setir.strip() for setir in fayl.readlines()]
    except FileNotFoundError:
        return []
print(fayldan_oxu("test.txt"))
print(fayldan_oxu("yoxdur.txt"))
print(fayldan_oxu("bos.txt"))"""

"""def elave_et(fayl_adi , setir):
    with open(fayl_adi , mode = 'a' , encoding='utf-8') as fayl:
        fayl.write(setir + "\n")

def say_setir(fayl_adi):
    try:
        with open(file=fayl_adi , mode='r' , encoding='utf-8') as file:
            return len(file.readlines())
    except FileNotFoundError:
        return 0
    
elave_et("qeyd.txt", "birinci qeyd")
elave_et("qeyd.txt", "ikinci qeyd")
elave_et("qeyd.txt", "ucuncu qeyd")

print(say_setir("qeyd.txt"))     
print(say_setir("yoxdur.txt"))"""
"""from datetime import datetime

def log_yaz(fayl_adi , *mesajlar , **melumat):
    vaxt = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    hisseler = list(mesajlar)
    for acar, deyer in melumat.items():
        hisseler.append(f"{acar}={deyer}")

    setir = f"[{vaxt}] " + " | ".join(hisseler)
    with open(fayl_adi, mode='a', encoding='utf-8') as fayl:
        fayl.write(setir.strip() + "\n")

log_yaz("log.txt", "Server başladı", "Port 8000", seviyye="INFO", modul="api")
log_yaz("log.txt", "Xəta baş verdi", seviyye="ERROR")
log_yaz("log.txt")"""

"""def fayla_yaz(fayl_adi, *setirler):
    with open(fayl_adi, mode='w', encoding='utf-8') as fayl:
        for setir in setirler:
            fayl.write(setir + "\n")
    return len(setirler)

def soz_say(fayl_adi, *, kicik_herf=True):
    try:
        with open(fayl_adi, mode='r', encoding='utf-8') as fayl:
            metn = fayl.read()
    except FileNotFoundError:
        return {}

    if kicik_herf:
        metn = metn.lower()

    netice = {}
    for soz in metn.split():
        netice[soz] = netice.get(soz, 0) + 1
    return netice

fayla_yaz("metn.txt", "Salam dünya salam", "Dünya gözəldir Salam")
print(soz_say("metn.txt"))
print(soz_say("metn.txt", kicik_herf=False))
print(soz_say("yoxdur.txt"))
"""
"""from math import prod
from datetime import datetime

def log_yaz(fayl_adi , *mesajlar , **melumat):
    vaxt = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    hisseler = list(mesajlar)
    for acar , deyer in melumat.items():
        hisseler.append(f'{acar} = {deyer}')
    setir = f"[{vaxt}] " + " | ".join(hisseler)

    with open(fayl_adi, mode='a', encoding='utf-8') as fayl:
        fayl.write(setir.strip() + "\n")


def hesabla(emeliyyat, *reqemler):
    while True:
        match emeliyyat:
            case 'topla' :
                netice = sum(reqemler)
            case 'vur' :
                netice = prod(reqemler)
            case 'max' :
                netice = max(reqemler)
            case _:
                raise ValueError(f"Yanlış əməliyyat: {emeliyyat}")
        log_yaz("hesab.log", f"{emeliyyat}{reqemler} -> {netice}")
        return netice
print(hesabla("topla", 1, 2, 3))   
print(hesabla("vur", 2, 3, 4))     
print(hesabla("max", 5, 9, 2))   

try:
    hesabla("bol", 1, 2)
except ValueError as err:
    print("Xəta:", err)"""
