from pwn import *


def processFuture():
    io = process(["sh", "-c", "echo $MYENV"], env={"MYENV": "MYVAL"})
    print(io.recvline())


processFuture()
