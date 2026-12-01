import asyncio

async def College():
    print("College started")
    await asyncio.sleep(2)

    print("Practical exam")
    await asyncio.sleep(1)

    print("college completed")
asyncio.run(College())