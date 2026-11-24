import os

def titulo(texto):
    os.system('cls')
    print(texto.upper())
    print('-' * (len(texto) + 1), '\n')

def t1():
    # --> Desempacotamento - Starred expression
    titulo('Desempacotamento com Starred Expression')
    numeros = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
    print(f'Lista original: {numeros}\n')
    print(f'Desempacotamento para os últimos números')
    x, y, *restante = numeros
    print(x, y, restante, '\n')

    print(f'Desempacotamento para os primeiros números')
    *_, x, y = numeros
    print(_, x, y, '\n')

    print(f'Desempacotamento para os números que estão entre várias no começo e no final')
    x, *_, y = numeros
    print(x, _, y, '\n')
    print()
    
    
def t2():
    # --> Desempacotamento em parâmetros de funções
    def maior(num1, num2):
        if num1 > num2:
            return num1
        return num2
    numeros = [4, 9] 

    # maior_numero = maior(numeros[0], numeros[1])
    maior_numero = maior(*numeros)
    print(maior_numero)
    print()


def t3():
    # --> Desempacotamento de tuplas e dicionários
    def escreve_mensagem(saldacao, nome):
        print(f'{saldacao}, {nome}')
    mensagem = {'saldacao': 'Bem-vindo', 'nome': 'Jeff'}
    escreve_mensagem(**mensagem)
    print()


def t4():
    titulo('Testes')

    lista = [1, 2, 3]
    tupla = (4, 5, 6)

    a, b, c = lista
    x, y, z = tupla

    print(a, b, c)
    print(x, y, z)
    print()

    print()

def t5():

    print()

def t6():

    print()

def t7():

    print()

def t8():

    print()

def t9():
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


t = 6; seleciona(t)


# try: ex = int(input('Selecione o exercício desejado: ')); seleciona(ex)
# except Exception as e: print(e)