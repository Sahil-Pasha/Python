import multiprocessing
import requests

def donwloadFile(url, name):
    print(f"Started Downloading {name}")
    response = requests.get(url)
    open(f"files/file{name}.jpg","wb").write(response.content)
    print(f"Finished Downloading {name}")

url = "https://picsum.photos/2000/3000"
pros = []
for i in range(5):
    # donwloadFile(url, i)
    p = multiprocessing.Process(target=donwloadFile, args=[url, i])
    p.start()
    pros.append(p)

for o in pros:
    p.join()






    