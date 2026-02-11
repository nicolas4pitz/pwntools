from pwn import *


def packagingUnpackaging():
    print(pack(1)) # mostra em 8 bytes o numero em pack
    print(pack(-1))
    print(pack(2**32 - 1))
    print(pack(1, endian='big'))
    print(p16(1)) # mostra apenas os primeiros 16 bits
    print(hex(unpack('AAAA'))) # mostra em hexadecimais
    print(hex(u16('AA')))

def fileIO(): #Ler/Escrever arquivos
    write('filename', 'data')
    print(read('filename'))
    read('filename', 1)

def hashingEncoding():
    print(urlencode("Hello, World"))
    print(unhex('776f726c64')) # World, Hex decimal for string
    print(hexdump(read('/home/aluno/threejs-awwards/src/iniciais/script1.js', 32)))

def patternGeneration():
    io = process('sh')
    io.send(cyclic(512))
    print(cyclic_find(0x61616178))

hashingEncoding()
