"""def ad_decaratoru(func) :
    def wrapper(*args , **kwargs):
        print('basladi')
        func(*args , **kwargs)
        print('bitdi')
    return wrapper

@ad_decaratoru
def ad_yaz(ad):
    print(f'Salam , {ad}')

ad_yaz(ad='elton')"""


"""def izle(func):
    def wrapper(*args , **kwargs):
        netice = func(*args , **kwargs)
        print(f'netice: {netice}')
    return wrapper

@izle
def topla_print(a : int , b : int) :
    print(a + b)

@izle
def topla_return(a : int , b : int):
    return a + b

topla_print(2, 3)
topla_return(2, 3)"""


"""from time import perf_counter

def vaxt_olc(func):
    def wrapper(x):
        baslangic = perf_counter()
        netice = func(x)
        son = perf_counter()
        return f'isleme saniyesi {son - baslangic}' , netice
    return wrapper


@vaxt_olc
def kvadrat(x: int | float) -> int | float:
    return x * x

n = kvadrat(8)
print(n)"""


"""def log_et(func):
    def wrapper(*args , **kwargs):
        print(f'funskiya: {func.__name__}')
        print(f'args: {args}')
        print(f'kwargs: {kwargs}')
        netice = func(*args , **kwargs)
        print(f'netice: {netice}')
        return netice
    return wrapper

@log_et
def a(x:int|float , y:int|float) -> int|float:
    return x + y
@log_et
def b(ad , yas=18) :
    return f'{ad} {yas}'
@log_et
def c(*ededler , **ayarlar):
    return sum(ededler)

a(1, 2)
a(x=1, y=2)
b("Ali", yas=20)
c(1, 2, 3, kod=5)

n = a(1, 2)      
print(n) """
"""
from math import pow, factorial
from time import time_ns


def calculate_time_execution(func):
    def wrapper(*args, **kwargs):
        start_time = time_ns()
        func(*args, **kwargs)
        end_time = time_ns()
        print(f'Perfomace: {end_time - start_time} ns')

    return wrapper


@calculate_time_execution
def calculate_pow(x: int, y: int):
    print(f'Sonuç: {pow(x, y)}')


@calculate_time_execution
def calculate_factorial(number: int):
    print(f'Sonuç: {factorial(number)}')


@calculate_time_execution
def sum_number(x: int, y: int, z: int):
    print(f'Sonuç: {x + y + z}')


calculate_pow(x=2, y=3)
calculate_factorial(number=5)
sum_number(x=1, y=2, z=3)"""

"""
from datetime import datetime


def log_info(func):
    def wrapper(*args, **kwargs):
        print(
            f'Yapılan İşlem: {func.__name__}\n'
            f'İşlem Tarihi: {datetime.now()}'
        )
        return func(*args, **kwargs)

    return wrapper


@log_info
def para_cekme(hesap_no: str, bakiye: int, cekilecek_tutar: int):
    bakiye -= cekilecek_tutar
    return (
        f'Bu {hesap_no}, para çekildi..!\n'
        f'Güncel Bakiye: {bakiye}'
    )


@log_info
def para_yatirma(hesap_no: str, bakiye: int, yatirilacak_tutar: int):
    bakiye += yatirilacak_tutar
    return (
        f'Bu {hesap_no}, para yatırıldı..!\n'
        f'Güncel Bakiye: {bakiye}'
    )


print(
    para_cekme(
        hesap_no='1234456',
        bakiye=1000,
        cekilecek_tutar=500
    )
)"""

"""def is_manager(func):
    def wrapper(user):
        if user.get('role') in ['manager', 'general manager']:
            return func(user)
        else:
            print(f'{user.get("username")} - {user.get("role")}\nRaporu görüntüleme yetkiniz bulunmamaktadır..!')

    return wrapper


@is_manager
def get_report(user):
    print(f'{user.get("username")} - {user.get("role")}\nReport görüntülendi..!')


user_1 = {
    'username': 'Hasan Cobanoğlu',
    'role': 'manager'
}

user_2 = {
    'username': 'Rana Nur Ceylan',
    'role': 'general manager'
}

user_3 = {
    'username': 'Burak Yılmaz',
    'role': 'Irgat'
}

get_report(user_1)
get_report(user_3)
get_report(user_2)"""


