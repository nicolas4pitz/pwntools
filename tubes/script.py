from pwn import *


def processFuture():
    io = process("sh")
    io.sendline("echo Hello World")
    print(io.recvline())


def commandLineArgs():
    io = process(["sh", "-c", "echo $MYENV"], env={"MYENV": "MYVAL"})
    print(io.recvline())


def binaryRead():
    io = process(
        [
            "sh",
            "-c",
            "echo A; sleep 1; echo B; sleep 1; echo C; sleep 1; echo D; sleep 1",
        ]
    )

    print(io.recv())
    print(io.recvn(4))
    print(hex(io.unpack()))


def interactiveShell():
    io = process("sh")

    io.interactive()


def netWorking():
    io = remote("google.com", 80)
    io.send("GET /\r\n\r\n")
    print(io.recvline())


def netWorkingProtocol():
    dns = remote("8.8.8.8", 53, typ="udp")
    tcp6 = remote("google.com", 80, fam="ipv6")
    client = listen(8080).wait_for_connection()


def sshConnection():
    session = ssh("bandit0", "bandit.labs.overthewire.org", 2220, password="bandit0")

    io = session.process("/bin/sh", env={"PS1": ""})
    io.sendline("echo Hello, world!")
    io.recvline()


def serialTube():
    io = serialtube("/dev/ttyUSB0", baudrate=115200)


serialTube()
