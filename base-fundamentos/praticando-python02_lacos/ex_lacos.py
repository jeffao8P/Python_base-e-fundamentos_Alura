import os

def titulo(texto):
    os.system('cls')
    print(texto.upper())
    print('-' * (len(texto) + 1), '\n')

def ex1(): 
    titulo('EX1 - Lista de Clientes')
    clientes = ['João', 'Maria', 'Carlos', 'Ana', 'Beatriz']
    escreva = ''
    
    for cliente in clientes:
        print(cliente)
    #     escreva += cliente + " - "
    # print(escreva.removesuffix(' - '))
    print()

def ex2(): 
    titulo('EX2 - Contador 10')
    contador = 0
    
    while contador < 10:
        print('Processando dados...')
        contador += 1
    print()

def ex3(): 
    titulo('EX3 - Repetição: Bem-vindo')

    for i in range(5):
        print('Bem-vindo ao Buscante!')
    print()

def ex4(): 
    titulo('EX4 - Calculando a soma da lista')
    val = [10, 20]
    new = ''

    # - Adicionando novos valores a lista
    while new != 0:
        os.system('cls')
        print(val)
        try:
            new = int(input('Insira um valor válido à lista ou 0 para parar: '))
            if new > 0: val.append(new)
        except Exception as e: input(f'Erro: {e}\nPressione uma tecla para sair:')
    
    # - Soma de números na lista com os novos valores adicionados
    titulo('EX4 - Calculando a soma da lista'); print(val)
    soma = 0
    for i in val:
        soma += i
    print(f'A soma total das receitas é: {soma}')
    print()

def ex5(): 
    titulo('EX5 - Organizando Portifólio')
    projetos = ['website', 'jogo', 'análise de dados', None, 'aplicativo móvel']

    for projeto in projetos:
        print(projeto) if projeto != None else print('Projeto ausente')
    print()

def ex6(): 
    titulo('EX6 - Buscador de Livros')
    livros = ['1984', 'A Revolução dos Bichos', 'Dom Casmurro', 'O Pequeno Príncipe', 'O Hobbit', 'O Alienista']
    selec = input('Digite o nome do livro que procura: ')
    busca = 0

    for livro in livros:
        if livro.lower() == selec.lower(): print(f'Livro encontrado: {livro}'); busca = 1; break
    
    if busca == 0: print(f'O livro {selec} não foi encontrado')

    print()

def ex7(): 
    titulo('EX7 - Controle de Estoque')
    estoque = 5

    while estoque > 0:
        estoque -= 1
        print(f'Venda realizada! Estoque restante: {estoque}')
    print('Estoque esgotado')

    print()

def ex8(): 
    titulo('EX8 - Contagem Regressiva')

    for i in range(10, 0, -1):
        print(f'Faltam apenas {i} segundos - Não perca essa oportunidade!') if i % 2 == 0 else print(f'A contagem continua: {i} segundos restantes')
    print('\nAproveite a promoção agora!')

    print()

def ex9(): 
    titulo('EX9 - Buscante de livros')
    livros = [
        {'nome': '1984', 'estoque': 4},
        {'nome': 'Dom Casmurro', 'estoque': 0},
        {'nome': 'A Revolução dos Bichos', 'estoque': 1},
        {'nome': 'O Hobbit', 'estoque': 0},
        {'nome': 'Sherlock', 'estoque': 1}
        ]
    
    # aux = livros[2]
    # if aux['estoque'] > 0: print('é assim crl')
    for livro in livros: 
        if livro['estoque'] == 0: continue
        print(f'Livro disponível: {livro['nome']}')

    print()

def ex10(): 
    while True:
        titulo('EX10 - Validação de Login')
        usu = input('Digite seu nome de usuário: ')
        senha = input('Digite sua senha: ')
        if len(usu) < 5: input('\nO nome de usuário deve ter pelo menos 5 caracteres. '); continue
        if len(senha) < 8: input('\nA senha deve ter pelo menos 8 caracteres. '); continue
        break
    print('\nCadastro realizado com sucesso! ')

    print()

ex10()