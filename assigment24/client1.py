
import websockets
import asyncio


async def receive_message(websocket):
    async for message in websocket:
        print(message)


async def send_message(websocket):
    while True:
        message = await asyncio.to_thread(input, "Enter your message: ")

        if message.lower() == "exit":
            break
        else:
            await websocket.send(message)


async def main():
    username = input("Enter your username: ")

    async with websockets.connect("ws://localhost:8000") as websocket:
        await websocket.send(username)

        receive_task = asyncio.create_task(receive_message(websocket))

        try:
            await send_message(websocket)
        finally:
            receive_task.cancel()
            try:
                await receive_task
            except asyncio.CancelledError:
                pass


if __name__ == "__main__":
    asyncio.run(main())
