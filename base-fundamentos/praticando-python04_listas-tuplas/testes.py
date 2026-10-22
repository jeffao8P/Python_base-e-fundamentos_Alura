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

    # --> Desempacotamento - starred expression
    numeros = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
    x, y, *outros = numeros
    print(x, y, outros)
    x, *_, y = numeros
    print(x, outros, y)
    *_, x, y = numeros
    print(outros, x, y)

    # --> Desempacotamento em parâmetros de funções
    """def maior(num1, num2):
        if num1 > num2:
            return num1
        return num2
    numeros = [4, 9] 
    # maior_numero = maior(numeros[0], numeros[1])
    maior_numero = maior(*numeros)
    print(maior_numero)"""

    # --> Desempacotamento de tuplas e dicionários
    """def escreve_mensagem(saldacao, nome):
        print(f'{saldacao}, {nome}')
    mensagem = {'saldacao': 'Bem-vindo', 'nome': 'Jeff'}
    escreve_mensagem(**mensagem)
    """
    print('\n')

testes()