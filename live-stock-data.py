import asyncio
import websockets
import json


URI = "wss://stream.data.alpaca.markets/v2/iex" # Example public WebSocket URI
# The subscription message specifies what data to receive

AUTH_MESSAGE = json.dumps({
    "action": "auth",
    "key": "PKED2N5P6KFDMPZN2NEY5DE7MN",
    "secret": "3WSTkx2TS9SaCTqr6ohBeYQdaLFgsFMCrCowkufRAN5C"
})
SUBSCRIPTION_MESSAGE = json.dumps({
    "action": "subscribe",
    "bars": ["*"],
})



async def listen_to_channel():
    # Use an async context manager to connect and automatically close the connection
    async with websockets.connect(URI) as websocket:
        print(f"Connected to {URI}, authenticating...")
        await websocket.send(AUTH_MESSAGE)
        print(websocket.recv())
        print("Subscribing...")
        await websocket.send(SUBSCRIPTION_MESSAGE)
        print("Subscribed. Starting to receive data...")

        # Enter an infinite loop to continuously receive messages
        most_recent_minute_data = []

        ticker_counter = {}

        while True:
            try:
                data = await websocket.recv() # Receive data from the server
                # Data is often in JSON format, so parse it
                message = json.loads(data)

                
                if "t" in message[0]:
                    if (len(most_recent_minute_data) == 0 or message[0]["t"].split(":")[1] != most_recent_minute_data[0]["t"].split(":")[1]):
                        with open("most-recent-minute.json", "w") as file:
                            json.dump(most_recent_minute_data, file)
                            file.write("\n"+str(len(most_recent_minute_data)))
                        most_recent_minute_data = message
                    else:
                        most_recent_minute_data += message

                    if message["S"] in ticker_counter:
                        ticker_counter[message["S"]] += 1
                    else:
                        ticker_counter[message["S"]] = 1

                print(f"Received: {message}")
                print(len(message))
                print(ticker_counter)
            except websockets.exceptions.ConnectionClosed:
                print("Connection closed. Reconnecting...")
                break # Exit loop to allow re-connection logic if needed

# Run the asynchronous function
if __name__ == "__main__":
    asyncio.run(listen_to_channel())
