# print("python api calling with fakestoreapi")

import requests

apiUrl="https://fakestoreapi.com/products"

print(requests.get(apiUrl),"7")

response=requests.get(apiUrl)

if response.status_code == 200:
    # print()
    # a=response.text
    a=response.json()
    # print(type(a),"data")
    for i in range(len(a)):
        if a[i]["category"] == "men's clothing":
            print(a[i]["title"],"mens clothing")
else:
    print("condition not natchinhg")    