import os

def titulo(texto):
    os.system('cls')
    print(texto.upper())
    print('-' * (len(texto) + 1), '\n')


def testes():
    titulo('Testes')
    """ lista = [1, 2, 3]
    tupla = (4, 5, 6)

    a, b, c = lista
    x, y, z = tupla

    print(a, b, c)
    print(x, y, z) """

    print('\n')

testes()