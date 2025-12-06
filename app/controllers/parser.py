#!/usr/bin/python3


#   Import libraries


from telethon import TelegramClient, events, sync
from telethon.tl.types import MessageEntityTextUrl, MessageEntityUrl
from ..config.config_reader import myConfigReader


class TelegramParser:
    sort_post = []


    def __init__(self):
        self.telegramClient = TelegramClient(session = "parsing.session",
                                        api_id = myConfigReader.api_id.get_secret_value(),
                                        api_hash = myConfigReader.api_hash.get_secret_value(),
                                        system_version = "4.16.30-vxCUSTOM")
        #self.telegramClient.start()

    async def appendDataToList(self, data):
        self.sort_post.append(data)
        print(f"Message = {data}")


    def removeDataFromList(self):
        self.sort_post.pop()


    async def startTelegram(self):
        await self.telegramClient.start()
        print(f"[+] Telegram connected!")

    async def startParsing(self):
        #await self.telegramClient.start()
        print(f"[+] Telegram ready!")
        last_post = ""
        posts = await self.telegramClient.get_messages(myConfigReader.url_channel.get_secret_value(), limit = 100)
        for post in posts:
            post_last = post.text
            if post_last[0] == "💎":
                last_post = post_last
                break
            else:
                continue
        

        if last_post == "":
            return "None"
        

        if (len(last_post[0]) or self.sort_post[0] != last_post):
            await self.appendDataToList(last_post)
            return self.sort_post[0]
        elif self.sort_post[0] == last_post:
            return "None"
        else:
            self.removeDataFromList()
            self.appendDataToList(last_post)
            return self.sort_post[0]


'''sortPost = []   #   List for ready post


#   Connect to Telegram Channel

telegramClient = TelegramClient(session = "parsing.session",
                                api_id=myConfigReader.api_id.get_secret_value(),
                                api_hash=myConfigReader.api_hash.get_secret_value(),
                                system_version="4.16.30-vxCUSTOM")
telegramClient.start()


#   Function for webscrapping messages from telegram channel


def startParsing():
    last_post = ""
    posts = telegramClient.get_messages(myConfigReader.url_channel.get_secret_value(), limit = 20)
    for post in posts:
        post_last = post.text
        if post_last[0] == "💎":
            last_post = post_last
            break
        else:
            continue
    

    if last_post == "":
        return 0
    

    if (len(sortPost) == 0):
        sortPost.append(last_post)
        return sortPost[0]
    elif sortPost[0] == last_post:
        return 0
    else:
        sortPost.pop()
        sortPost.append(last_post)
        return sortPost[0]'''