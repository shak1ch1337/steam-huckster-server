#!/usr/bin/python3


#   Import libraries

from app.controllers.server import Server
from app.controllers.parser import TelegramParser
import threading
import asyncio
import time


currentPost = "first"
lastPost = "seocnd"


tgPars = TelegramParser()


async def coroutine():
    #global currentPost
    await asyncio.sleep(20)
    result = await tgPars.startParsing()
    if result == "None":
        pass
    else:
        return result
    



async def main():
    global currentPost
    global lastPost


    #pars = asyncio.create_task(tgPars.startParsing())


    await tgPars.startTelegram()
    server = Server()
    start_server = threading.Thread(target=server.startServer)
    start_server.daemon = True
    start_server.start()
    

    while True:
        print(f"Current - {currentPost}\n")
        print(f"Last - {lastPost}\n\n")
        task = asyncio.create_task(coroutine())
        currentPost = await task
        if currentPost == lastPost:
            continue
        else:
            server.broadcast(currentPost)
            lastPost = currentPost
        time.sleep(0.1)
    


if __name__ == "__main__":
    asyncio.run(main())