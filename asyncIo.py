import time
import asyncio

async def function1():
    await asyncio.sleep(1)
    print("func 1")
    return "Result 1"

async def function2():
    await asyncio.sleep(1)
    print("func 2")
    return "Result 2"

async def function3():
    await asyncio.sleep(4)
    print("func 3")
    return "Result 3"

# async def main():
#     task = asyncio.create_task(function1())
#     # await function1()
#     await function2()
#     await function3()

# asyncio.run(main())

async def main():
    L = await asyncio.gather(
        function1(),
        function2(),
        function3(),
    )
    print(L)  # This will now print: ['Result 1', 'Result 2', 'Result 3']

# To run the script, make sure to call the main function
if __name__ == "__main__":
    asyncio.run(main())
