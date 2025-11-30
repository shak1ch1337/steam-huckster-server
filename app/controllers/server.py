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
#import requests
import json
import asyncio


#currentPost = ""
#lastPost = ""





class Server:
    clients = []
    clients_lock = threading.Lock()


    def __init__(self):
        self.server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        self.server.bind((myConfigReader.address.get_secret_value(), int(myConfigReader.port.get_secret_value())))
        self.server.listen(5)
        print(f"[*] Server ready to start!")


    def remove_client(self, client_socket):
        if client_socket in self.clients:
            self.clients.remove(client_socket)
    

    def handleClient(self, client_socket, addr):
        print(f"[+] Client {addr} connected!")
        try:
            while True:
                sleep(0.1)
        except Exception as e:
            print(f"Error {e}")
        finally:
            self.remove_client(client_socket)
            client_socket.close()
            print(f"[*] Client {addr} disconnected!")
    

    def broadcast(self, message):
        for client_sockets in self.clients:
            try:
                client_sockets.send(message.encode("UTF-8"))
            except:
                self.remove_client(client_sockets)
        
    

    def startServer(self):
        while True:
            self.connection, self.address = self.server.accept()
            self.clients.append(self.connection)
            clientHandler = threading.Thread(target=self.handleClient, args=(self.connection, self.address))
            clientHandler.start()
