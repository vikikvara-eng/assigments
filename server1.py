
import websockets
import asyncio

clients = {}


async def broadcast(message):
    disconnected = []

    for client in clients:
        try:
            await client.send(message)
        except websockets.exceptions.ConnectionClosed:
            disconnected.append(client)

    for client in disconnected:
        clients.pop(client, None)


async def handler(websocket):
    username = await websocket.recv()

    clients[websocket] = username

    await broadcast(f"{username} joined the chat")

    try:
        async for message in websocket:

            if message.startswith("/echo "):
                text = message[6:]
                await websocket.send(text.upper())

            elif message == "/users":
                users = ", ".join(clients.values())
                await websocket.send(f"Online users: {users}")

            else:
                await broadcast(f"[{username}]: {message}")

    finally:
        clients.pop(websocket, None)
        await broadcast(f"{username} left the chat")


async def main():
    async with websockets.serve(handler, "localhost", 8000):
        print("Server started...")
        await asyncio.Future()


if __name__ == "__main__":
    asyncio.run(main())
