import requests

apiURL="https://jsonplaceholder.typicode.com/albums"
apiURL2="https://jsonplaceholder.typicode.com/posts"

response=requests.get(apiURL2)

if response.status_code ==200:
    data=response.json()
    # print(data,"data")
    for i in data:
        if i["id"]<=10:
            print(i["body"],"body")