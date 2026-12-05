"""from requests import get
from requests.exceptions import HTTPError , ConnectionError , Timeout , RequestException
from pprint import pprint"""

"""try:

    end_point = 'https://newsapi.org/v2/everything?q=tesla&from=2026-11-05&sortBy=publishedAt&apiKey=eaf635fca95c43c4b51516b7446225c2'

    response = get(end_point , timeout=10) # 6000 əvəzinə 10 saniyə
    response.raise_for_status() # 401, 404 kimi xətalarda HTTPError atır

    datas = response.json()
    print(datas)
except HTTPError as err:
    print(f'HTTP Error: {err}')
except ConnectionError as err:
    print(f'Connection Error: {err}')
except Timeout as err:
    print(f'Timeout Error: {err}')
except RequestException as err:
    print(f'General Error: {err}')

for datan in datas.get('articles'):
    print(datan.get('author'))
    print(datan.get('title'))"""



"""from requests import get , post , put , delete
from requests.exceptions import HTTPError, ConnectionError, Timeout, RequestException

base = "https://dummyjson.com/products"

try:
    #! get =  get melumatlari alir
    response = get(base , timeout=10 , params={"limit":30})
    response.raise_for_status()
    data = response.json()
    print(data)

    print("status code : " , response.status_code)
    print("Cəmi məhsul:", data["total"])

    for m in data.get('products'):
        print(m.get('title'))
    
        #! axtaris 

    r = get(f"{base}/search", params={"q": "Essence Mascara"}, timeout=10)
    for m in r.json()["products"]:
        print(m["id"], m["title"])


    #! post = gondermek
    yeni = {'title' : 'Boks elceyi' , "price" : 59.99}
    r = post(f'{base}/add' , json=yeni , timeout=10)
    r.raise_for_status()
    print("post:" , r.status_code , r.json())

    #! yenilemek melumati isdediyimizle
    r = put(f'{base}/1' , json={'title' : 'yeni ad' , 'price': 99 } , timeout = 10)
    r.raise_for_status()
    print("PUT:", r.status_code, r.json())

    #! silmek
    r = delete(f"{base}/1", timeout=10)
    r.raise_for_status()
    print("DELETE:", r.status_code, r.json())

except HTTPError as err:
    print("HTTP xətası:", err.response.status_code, err)
except Timeout:
    print("Vaxt bitdi")
except ConnectionError:
    print("Qoşulmaq alınmadı")
except RequestException as err:
    print("Ümumi xəta:", err)"""

