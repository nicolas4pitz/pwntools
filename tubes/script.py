from pwn import *


def processFuture():
    io = process("sh")
    io.sendline("echo Hello World")
    print(io.recvline())

def commandLineArgs():
    io = process(['sh', '-c', 'echo $MYENV'], env={'MYENV': 'MYVAL'})
    print(io.recvline())
    
def binaryRead():
    io = process(['sh', "-c", "echo A; sleep 1; echo B; sleep 1; echo C; sleep 1; echo D; sleep 1"])
    
    print(io.recv())
    print(io.recvn(4))
    print(hex(io.unpack()))

def interactiveShell():
    io = process('sh')

    io.interactive()

interactiveShell()
