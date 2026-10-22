import os
#[ expressão for item in iterável ]
#[ expressão for item in iterável if condição]

def ex1():
    # Sem List Comprehesion
    numeros = [1, 2, 3, 4, 5]
    dobrados = []
    for n in numeros:
        dobrados.append(n * 2)
    print(dobrados)

    # Com List Comprehesion
    numeros = [1, 2, 3, 4, 5]
    dobrados = [n * 2 for n in numeros]
    print(dobrados)

    print()

def ex2():
    precos = [100, 250, 400]
    precos_com_desconto = [preco * 0.9 for preco in precos]
    print(f'Preço original: {precos} \nPreço com desconto: {precos_com_desconto}')
    print()

def ex3():
    idades = [12, 16, 18, 21, 14]
    maiores_18 = [idade for idade in idades if idade >= 18]
    print(f'Idade dos Membros: {idades} \nMaiores de 18: {maiores_18}')
    print()

def ex4():
    nomes = [" Ana ", "joão", " MARIA "]
    nomes_formatados = [nome.strip().title() for nome in nomes]
    print(f'Nomes:{nomes} \nNomes Formatados: {nomes_formatados}')
    print()

def ex5():
    usuarios = [
        {"nome": "Ana", "ativo": True},
        {"nome": "João", "ativo": False},
        {"nome": "Maria", "ativo": True}
    ]

    usuario_ativos = [usuario['nome'] for usuario in usuarios if usuario['ativo']]
    print(f'Usuários: {usuarios} \nUsuários ativos: {usuario_ativos}')
    print()

def ex6():
    # Modelo que não deve ser usado para uma list comprehension
    numeros = [1, 2, 3, 4, 5, 6, 7, 8, 9]
    resultado = [x  if x > 0 else 0 for x in numeros if x % 2 == 0]
    print(f'Numeros: {numeros} \nResultado: {resultado}')
    print()

def ex7():
    def aplicar_desconto(preco):
            return preco * 0.9
    precos = [100, 250, 400]
    precos_com_desconto = [aplicar_desconto(p) for p in precos]
    print(f'Preços Sem Desconto: {precos} \nPreços Com Desconto:{precos_com_desconto}')
    print()

def ex8():
    numeros = [1, 2, 3, 4, 5, 6, 7, 8, 9]
    num_lamb = list(map(lambda x: x * 2, numeros))
    print(num_lamb)
    print()

def ex9():
    print()
    print()

def ex10():
    print()
    print()

# Automatização de escolha e repetição
def seleciona(n):
    escolha = n
    reini = -1
    while reini != 0:
        repita = escolha 

        if (escolha == -1): escolha = int(input("Escolha o exemplo: "))

        match (escolha):
            case 1: ex1()
            case 2: ex2()
            case 3: ex3()
            case 4: ex4()
            case 5: ex5()
            case 6: ex6()
            case 7: ex7()
            case 8: ex8()
            case 9: ex9()
            case 10: ex10()
            case 123: break
            case _: print(f'Erro! Exercício não encontrado.')
        escolha = repita

        # - Colocar um try Exception aqui para evitar erros
        if reini == -1: break
        elif reini != -2: reini = abs(int(input("Digite 0 para parar ou qualquer outro número para continuar: ")))


os.system('cls')     


ex = 8; seleciona(ex)


# try: ex = int(input('Selecione o exercício desejado: ')); seleciona(ex)
# except Exception as e: print(e)