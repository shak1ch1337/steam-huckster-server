#!/usr/bin/python3


#   Import libraries

from app.controllers.server import Server, getPosts, getPostsCall
import threading


def main():
    parsing = threading.Thread(target=getPostsCall)
    parsing.start()


    server = Server()
    server.startServer()

    
    


if __name__ == "__main__":
    main()
