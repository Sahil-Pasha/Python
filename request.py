import requests

# GET request

# response = requests.get("https://google.com") 

# print(response.text)

#POST Request

url = "https://jsonplaceholder.typicode.com/posts"

data = {
    "title": "Farhan pasha",
    "body": "This is my alias name",
    "userId": 420
}

headers = { 
    'Content-type' : 'application/json; charset=UTF-8',
}

response = requests.post(url, headers=headers, json=data)

print(response.text)

# We can make more requests like PUT and DELETE also and we have beautifulSoup module to print the 
# headings and do lot of things so plese explore when you have time for this.