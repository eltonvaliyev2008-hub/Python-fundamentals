"""def create_email(full_name: str , domain_name:str):
    parcalamaq = full_name.strip().lower().split(" ")
    son_mail = f'{parcalamaq[0]}.{parcalamaq[-1]}{domain_name}'
    print(son_mail)

create_email(full_name="Elton huseyn Veliyev" , domain_name='@gmail.com')"""

"""def ededlerin_vurulmasi_3dene(a:int = 1 , b:int = 1, c:int = 1):
    return a * b * c
print(ededlerin_vurulmasi_3dene(a=3 , b=4 , c=5))"""

"""def tekrar_sozleri_cixartmaq(ifade: str) -> str:
    result = ifade.split(' ')
    en_son_netice = []
    for netice in result:
        if netice not in en_son_netice:
            en_son_netice.append(netice)
        

    yekun_soz = ' '.join(en_son_netice)
    return yekun_soz

print(tekrar_sozleri_cixartmaq('merhaba ben burak burak merhaba ben'))"""
"""
from random import randint

def tesafudi_ededler(a : int , b : int , sayi : int) -> list[int]:
    result = []
    for i in range(sayi):
        d = randint(a=a , b=b)
        result.append(d)
    
    return result

def tek_cut(sayilar : list[int]) -> list[int]:
    tek = []
    cut = []

    for sayi in sayilar:
        if sayi % 2 == 0:
            cut.append(sayi)
        else:
            tek.append(sayi)

    return tek , cut

tesadufi = tesafudi_ededler(a = 0 , b = 100 , sayi = 10)
tek , cut = tek_cut(sayilar = tesadufi)
print(tek)
print(cut)"""

"""from random import randint
def tesafudi_ededler(a : int , b : int , sayi : int) -> list[int]:
    result = []
    for i in range(sayi):
        d = randint(a=a , b=b)
        result.append(d)
    
    return result

def find_frequancy(numbers: list[int]) -> dict[int , int]:
    result = {}

    for number in numbers:
        if number in result.keys():
            result[number] += 1
        else:
            result[number] = 1

    return result

tesadufi = tesafudi_ededler(a = 0 , b = 10 , sayi = 50)

netice = find_frequancy(numbers=tesadufi)
print(netice)"""


"""users = {
    'xyz.xyz@skilledhub.com': 'pwd',
}


def is_pwd_valid(password: str) -> bool:
    ch_set = set(password)

    result = (
        any(ch.isupper() for ch in ch_set) and
        any(ch.islower() for ch in ch_set) and
        any(ch.isdigit() for ch in ch_set) and
        any(not ch.isalnum() for ch in ch_set)
    )

    return result


def is_mail_valid(mail_address: str) -> bool:
    try:
        if '@' not in mail_address:
            raise TypeError('The mail address must contaion the "@" symbol...!')

        if mail_address in users.keys():
            raise ValueError('This email address already has been taken..!')

        return True
    except (TypeError, ValueError) as err:
        print(err)
        return False


def sign_up(mail_address: str, password: str) -> str:
    if is_pwd_valid(password=password) and is_mail_valid(mail_address=mail_address):
        users[mail_address] = password
        return 'Your membership has been completed..!'
    else:
        return 'Invalid credentials..!'


def sign_in(mail_address: str, password: str) -> str:
    for key, values in users.items():
        if key == mail_address and values == password:
            return f'Welcome, {mail_address}..!'
    return 'Invalid Credentials..!'


def main():
    process = input('Type process name: ')

    match process:
        case 'sign in':
            print(
                sign_in(
                    mail_address=input('Mail Address: '),
                    password=input('Password')
                )
            )
        case 'sign up':
            print(
                sign_up(
                    mail_address=input('Mail Address: '),
                    password=input('Password')
                )
            )
        case _:
            print('Type a valid process name..!')


main()"""


"""products = [
    {'name': 'Lenovo X1 Carbon', 'price': 110_000, 'stock': 12},
    {'name': 'Lenovo Thinkpad', 'price': 89_000, 'stock': 7},
    {'name': 'Macbook Pro', 'price': 250_000, 'stock': 3},
    {'name': 'Macbook Air', 'price': 125_000, 'stock': 5},
    {'name': 'Asus Zenbook', 'price': 150_000, 'stock': 4},
    {'name': 'Monster Huma', 'price': 55_000, 'stock': 18},
    {'name': 'Monster Alba', 'price': None, 'stock': 0},
    {'name': None, 'price': 100_000_000, 'stock': 0},
]

def axtarilan_mehsul(mehsul: list, product_name: str, start_price: int, end_price: int) -> list | str:
    temp_list = []

    for m in mehsul:
        ad = m.get('name')
        qiymet = m.get('price')

        if ad is None or qiymet is None:      
            continue

        if product_name in ad and start_price < qiymet < end_price:
            temp_list.append(m)

    if temp_list:
        return temp_list
    return 'axtardiginiz mehsul tapilmadi'

netice = axtarilan_mehsul(mehsul=products, product_name='Lenovo', start_price=80_000, end_price=120_000)
print(netice)"""