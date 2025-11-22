#!/usr/bin/python3


#   Import libraries

import socket
import threading
#from app.config.config_reader import myConfigReader
#from app.controllers.parser import TelegramParser
from app.config.config_reader import myConfigReader
#from parser import TelegramParser
from app.controllers.parser import TelegramParser
from time import sleep
import requests
import json


currentPost = ""
lastPost = ""
tgPars = TelegramParser()


def getPosts(): #   РАЗОБРАТЬСЯ С ЭТИМ
    global currentPost
    global tgPars
    #data = requests.get("https://catfact.ninja/fact")
    #message = json.loads(data.text)
    currentPost = tgPars.startParsing()


def getPostsCall():
    while True:
        getPosts()
        sleep(20)


class Server:
    clients = []
    clients_lock = threading.Lock()


    


    def __init__(self):
        self.server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        self.server.bind((myConfigReader.address.get_secret_value(), int(myConfigReader.port.get_secret_value())))
        self.server.listen(5)
        print(f"[*] Server ready to start!")
    

    '''def getPosts(self):
        #self.currentPost = self.tgPars.startParsing()
        test = requests.get("https://catfact.ninja/fact")
        test_js = json.loads(test.text)
        self.currentPost = test_js["fact"]
    

    def getPostsCall(self):
        while True:
            self.getPosts()
            sleep(10)'''
    

    def handleClient(self, client_socket, addr):
        global currentPost
        global lastPost
        print(f"[+] New user {addr} connected! - 2\n")
        self.clients.append(client_socket)
        while True:
            try:
                with self.clients_lock:
                    for client in self.clients:
                        if currentPost != lastPost:
                            client.sendall(currentPost.encode("UTF-8"))
                            print(f"[+] Message {currentPost} send!\n{addr}")
                            lastPost = currentPost
                        else:
                            continue
            except Exception as e:
                print(f"[!] Warning! Error - {e}")
                break
        print(f"[*] Client {addr} disconnected!")
        with self.clients_lock:
            self.clients.remove(client_socket)
            client_socket.close()
    

    def startServer(self):
        while True:
            self.connection, self.address = self.server.accept()
            print(f"[+] New user {self.address} connected! - 1\n")
            clientHandler = threading.Thread(target=self.handleClient, args=(self.connection, self.address))
            clientHandler.start()
