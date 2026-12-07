"""def total(*args):
    return sum(args)

print(total(1, 2, 3))

print(total(9, 8, 12, 45, 23))

print(total())
"""

"""def concat_str(*args , seperator : str = ' '):
    return seperator.join(args)

print(concat_str("Elton", 'Veliyev', '36'))
print(concat_str("bugün", 'sinif'))"""

from datetime import datetime

"""def sys_log(*args):
    for msg in args:
        print(f'System log: {msg}\nLog Date: {datetime.now()}')

sys_log('Status Code --> 200', 'DB Connection has been lost', 'Passive')"""

"""def get_info(**kwargs):
    return (
        f'Full Name: {kwargs.get("full_name")}\n'
        f'Occupation: {kwargs.get("occupation")}\n'
        f'Alias: {kwargs.get("alias")}'
    )

print(get_info(full_name='Elton Veliyev'))
print(get_info(full_name='Musa eliyev', occupation='Chemist'))
print(get_info(full_name='Tahir musayev', occupation='Art Historian', alias='keko'))"""

from socket import gethostbyname , gethostname

"""def log(*args , **kwargs):
    return (
        f'Message: {kwargs.get("msg")}\n'
        f'IP Address: {kwargs.get("ip_address")}\n'
        f'Machine Name: {kwargs.get("machine_name")}\n'
        f'Exception Date: {kwargs.get("exception_date")}\n'
    )

print(
    log(
        msg='Internal Gateway',
        ip_address=gethostbyname(gethostname()),
        machine_name=gethostname(),
        exception_date=datetime.now()
    )
)
"""
"""
from socket import gethostbyname, gethostname
from datetime import datetime
from Crypto.Cipher import AES
from Crypto.Random import get_random_bytes

def sys_log(**kwargs) -> str:
    try:
        if '@' not in kwargs.get('email_address'):
            raise ValueError("Invalid email adrdress")
        return 'Your email address is valid..!'
    except ValueError as err:
        aes_key = get_random_bytes(16)
        aes_obj = AES.new(key=aes_key , mode = AES.MODE_GCM)
        chipper_text = aes_obj.encrypt(b'valueerrorhappen')
        with open(file=kwargs.get('file'), mode='a', encoding='utf-8') as file:
            file.write(str(chipper_text))
            file.write(' || ')
            file.write(f'Machine Name: {kwargs.get("machine_name")}')
            file.write(' || ')
            file.write(f'IP Address: {kwargs.get("ip_address")}')
            file.write(' || ')
            file.write(f'Exception Date: {kwargs.get("exception_date")}')
        return f'{err}'

print(
    sys_log(
        file='log.txt',
        machine_name=gethostname(),
        ip_address=gethostbyname(gethostname()),
        exception_date=datetime.now(),
        email_address='qwe.qwezxc.com'
    )
)"""


"""try:
    file = open(file='new_file.txt', mode='w', encoding='utf-8')
    file.write('Full Name: Burak Yılmaz\nOccupation: Developer\n')
    file.close()
except FileExistsError as err:
    print(err)
except FileNotFoundError as err:
    print(err)



try:
    file = open(file='new_file.txt', mode='a', encoding='utf-8')
    file.write('Full Name: İpek Yılmaz\nOccupation: Art Historian\n')
    file.close()
except FileExistsError as err:
    print(err)
except FileNotFoundError as err:
    print(err)
#endregion


try:
    file = open(file='new_file.txt', mode='r', encoding='utf-8')
    for line in file.readlines():
        print(line)
    file.close()
except FileExistsError as err:
    print(err)
except FileNotFoundError as err:
    print(err)



with open(file='new_file.txt', mode='a', encoding='utf-8') as file:
    file.write('Full Name: Hakan Yılmaz\nOccupation: Chemist\n')"""
