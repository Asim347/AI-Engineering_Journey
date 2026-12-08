import asyncio

async def greet():
    print("Hello")
    

    await asyncio.sleep(1)
    print("Welcome to async function")

    await asyncio.sleep(4)
    print("Task completed")

asyncio.run(greet())