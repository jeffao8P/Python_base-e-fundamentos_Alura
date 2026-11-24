import os

def titulo(texto):
    os.system('cls')
    print(texto.upper())
    print('-' * (len(texto) + 1), '\n')

def t1():
    titulo('Testes')

    lista = [1, 2, 3]
    tupla = (4, 5, 6)

    a, b, c = lista
    x, y, z = tupla

    print(a, b, c)
    print(x, y, z)

    # --> Desempacotamento - starred expression
    numeros = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
    x, y, *outros = numeros
    print(x, y, outros)
    x, *_, y = numeros
    print(x, outros, y)
    *_, x, y = numeros
    print(outros, x, y)
    print()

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

def t2():
    print('\n')
    n1 = 0
    n2 = 1
    cont = 0

    esco = int(input('Quantos números da sequência de Fibonacci? '))
    fibo = [n1, n2]
    while cont < esco:
        aux = n2 
        n2 += n1
        fibo.append(n2)
        n1 = aux
        cont += 1
    print(fibo)
    print()

    print('\n')
    n1 = 0
    n2 = 1
    cont = 0

def t3():
    # Diferença de Tamanha de Lista pra Tuplas
    print(().__sizeof__()) # Tupla
    print([].__sizeof__()) # Lista

    caelum_coordenadas = (-23.588254, -46.632477) # Determinando as coordenadas
    print(caelum_coordenadas) # Imprimindo Coordenadas
    print(type(caelum_coordenadas)) #Tipo da tupla

    # Nomeando Tuplas
    from collections import namedtuple
    Coordenadas = namedtuple('Coordenadas', ['latitude', 'longitude'])
    caelum_coordenadas = Coordenadas(latitude= -23.588254, longitude= -46.632477)
    print(caelum_coordenadas[0])
    print(caelum_coordenadas[1])
    print(caelum_coordenadas.latitude)
    print(caelum_coordenadas.longitude)
    print()
    print

def t4():
    print

def t5():
    print

def t6():
    print

def t7():
    print

def t8():
    print

def t9():
    class Produto(object): 
        def __init__(self, nome, valor, quantidade):
            self.__nome = nome 
            self.__valor = valor 
            self.__quantidade = quantidade

    def __repr__(self):
        return self.__nome
    
    def get_nome(self): 
        return self.__nome

    def get_valor(self):
        return self.__valor

    def get_quantidade(self):
        return self.__quantidade

    def impressao(self): 
        return "nome:%s valor:%s quantidade:%s" % (self.__nome, self.__valor, self.__quantidade)
    
    print()


def seleciona(n):
    escolha = n
    reini = -1
    while reini != 0:
        repita = escolha 

        if (escolha == -1): escolha = int(input("Escolha o exemplo: "))

        match (escolha):
            case 1: t1()
            case 2: t2()
            case 3: t3()
            case 4: t4()
            case 5: t5()
            case 6: t6()
            case 7: t7()
            case 8: t8()
            case 9: t9()
            case 123: break
            case _: print(f'Erro! Exercício não encontrado.')
        escolha = repita

        # - Colocar um try Exception aqui para evitar erros
        if reini == -1: break
        elif reini != -2: reini = abs(int(input("Digite 0 para parar ou qualquer outro número para continuar: ")))

os.system('cls')     


t = 1; seleciona(t)


# try: ex = int(input('Selecione o exercício desejado: ')); seleciona(ex)
# except Exception as e: print(e)