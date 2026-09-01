import threading

import time

from concurrent.futures import ThreadPoolExecutor

def func(second):
    print(F"Sleeping for {second} seconds...")
    time.sleep(second)
    return second

# time1 = time.perf_counter()
# Normal code
# func(4)
# func(2)
# func(1)

# time2 = time.perf_counter()
# print(time2 - time1)
# t1 = threading.Thread(target=func, args=[4])
# t2 = threading.Thread(target=func, args=[2])
# t3 = threading.Thread(target=func, args=[1])

# t1.start()
# t2.start()
# t3.start()

# t1.join() # I will stop untill t1 complete
# t2.join() # I will stop untill t2 complete
# t3.join() # I will stop untill t3 complete

# # Calculating time
# time3 = time.perf_counter()
# print(time3 - time1)


def poolingDemo():
    with ThreadPoolExecutor(max_workers=1) as executor:
        # future1 = executor.submit(func, 3)
        # print(future1.result())
        # future2 = executor.submit(func, 2)
        # print(future2.result())
        # future3 = executor.submit(func, 4)
        # print(future3.result())


        l = [3, 5, 7, 2]
        results = executor.map(func, l)
        for result in results:
            print(result)


poolingDemo()


