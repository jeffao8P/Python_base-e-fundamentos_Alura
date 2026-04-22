import os

def login():
    os.system('cls')
    usuario = 'jefferson'
    senha = 'devSemXp10000'
    acesso = 0
    tent = 0

    while acesso == 0:
        logUsu = input('Usuário: ')
        logSenh = input('Senha: ')
        if (logUsu != usuario) or (logSenh != senha):
            os.system('cls')
            print('Credenciais inválidas. Tente novamente.\n')
            tent += 1
            if tent == 3: 
                acesso = 2
                print('Acesso Bloqueado! \n')
        else:
            os.system('cls')
            print('Acesso Liberado! \n')
            acesso = 1

def coordenadas():
    os.system('cls')
    x = float(input('Digite a coordenada x: '))
    y = float(input('Digite a coordenada y: '))
    if (x > 0) and (y > 0): print('Primeiro Quadrante')
    elif (x < 0) and (y > 0): print('Segundo Quadrante')
    elif (x < 0) and (y < 0): print('Terceiro Quadrante')
    elif (x > 0) and (y < 0): print('Quarto Quadrante')
    else:
        print('O ponto está localizado no eixo ou origem.')
    print()

def titulo(texto):
    print(texto.upper())
    print('-' * (len(texto) + 1), '\n')

def ex1e2():
    os.system('cls')
    num = []
    nome = []
    anoNasc = []
    anoAtual = (2026, anoNasc)
    
    for i in range(10):
        try:
            num.append(int(input(f'Digite o {i+1}º número: ')))

        except Exception as e:
            print(f'Erro: {e}  \n'); num.append(0)

    print()
    for i in range(4):
        try:
            nome.append(input(f'Digite o {i+1}º nome: '))
        except: nome.append('None')

    print()
    try: anoNasc.append(int(input('Digite seu ano de nascimento: ')))
    except: print('Erro! Valor inválido!'); anoNasc.append('None')

    print(num)
    print(nome)
    print(anoAtual)

def ex3():
    os.system('cls')
    soma = 0
    titulo('Exibir ímpares de 1 a 10')
    for i in range(1, 11, 2):
        print(i, end = ' ')
        soma += i
    print('', '',  f'A soma dos números ímpares é igual a {soma}.', '', sep= '\n')

def ex4():
    os.system('cls')
    titulo('Contagem regressiva de 10 a 1')
    for i  in range (10, 0, -1): print(i, end = ' ')
    print('\n')

def ex5():
    os.system('cls')
    titulo('Tabuada de 1 a 10')
    try:
        n = int(input('Digite um número: '))
        print()
        for i in range(1, 11):
            print(f'{n} X {i} = {n * i}')
    except: print('Erro! Valor Inválido.')
    print()

def ex6():
    os.system('cls')
    titulo('Somador de lista')
    num = [3, 'b', 4, '34', 7.3, 63, 'a']
    soma = 0
    erroValNum = []
    print(num, '\n')
    valInv = 0
    for i in range(len(num)):
            try:
                valor = float(num[i])
                soma += float(num[i])
            except Exception as e: print(f'Ocorreu um erro: {e}'); erroValNum.append(i+1); valInv += 1
    print(f'\nA soma dos valores da lista é: {soma}')  
    print(f'Valores inválidos: {valInv}') 
    print(f'Posição dos valores inválidos: {erroValNum}\n')

def ex7():
    os.system('cls')
    n = []
    cont = 0
    x = 0
    media = 0

    while cont == 0:
        try:
            n.append(int(input('Digite um número: ')))
            media += n[x]
            x += 1
        except Exception as e: print(f'Erro: {e} \n')
        try:
            if int(input('Digite 1 para parar: ')) == 1: cont = 1
        except Exception as e: print(f'Erro: {e} ')
        print()

    try:
        media = media / x
    except ZeroDivisionError: print('Não há valores para gerar uma média.\n')

    print(f'Números: {n}')
    print(f'Vezes: {x}')
    print(f'Média: {media}')

def ex2_1a2():
    esco = 0
    esp = 0
    ind = {1:'Nome', 2:'Idade', 3:'Estado'}
    user = {'Nome':'Jefferson', 'Idade':24, 'Estado':'SP'}

    def menu():
        soma = 0
        os.system('cls')
        titulo('Ex1 e 2 - Cadastra de dados pessoais')
        
        for i in user.keys():
            esp = len(str(user[i])) if len(str(user[i])) > len(i) else len(i)
            esp += 4
            soma += esp
            print(f'{i:^{esp}}', end= '|')

        print(f'\n{'-' * len(user)}{'-' * soma}')
        
        for i in user:
            esp = len(str(user[i])) if len(str(user[i])) > len(i) else len(i)
            esp += 4
            print(f'{user[i]:^{esp}}', end='|')

        print('\n\n')
        print(f'===== OPÇÕES ====='.center(20))
        print('1- Modificar a idade', '2- Adicionar um Campo', '3- Remover um Campo', '4- Sair \n', sep= '\n')
    
    menu()
    while esco != 4:
        try:
            esco = int(input('Escolha uma opção: '))
            if esco == 1: 
                os.system('cls')
                user['Idade'] = int(input('Nova idade: '))
                menu()

            elif esco == 2: 
                os.system('cls')
                chave = input('Insira o nome do novo campo: ')
                if type(chave) == str: chave = chave.capitalize()
                valor = input(f'Insira o(a) {chave}: ')
                if type(valor) == str: valor = valor.capitalize()
                user[chave] = valor
                menu()

            elif esco == 3: 
                os.system('cls')
                chaves = list(user.keys())
                for c, i in enumerate(user.keys(), start=1):
                    esp = len(i) + 4
                    print(f'{c}- {i:^}', end= ' | ')
                print('\n')
                esco = int(input('Selecione a classe que deseja remover: ')) - 1
                conf = input(f'Digite sim para deletar {chaves[esco]}: ').lower()
                if conf == 'sim': del user[chaves[esco]]; del chaves[esco]; print()
                else: print('Operação cancelada!\n')
                input('Aperta uma tecla para continuar ')
                esco = 0
                menu()
                
        except Exception as e: print(f'Erro: {e} \n'); input('Digite uma tecla para continuar '); menu()

def ex2_3():
    os.system('cls')
    titulo('Ex 3 - Quadrados de 1 a 6')
    numeros_quadrados = {x: x ** 2 for x in range(1, 6)}
    print(numeros_quadrados)

def ex2_4():
    def verificador(cat):
        if cat in pessoa.keys(): print(f'Chave -{cat}- ENCONTRADA no dicionário.'); return True
        else: print(f'Chave -{cat}- NÃO ENCONTRADA no dicionário.'); return False
    parar = ''
    pessoa = {'nome':'Jefferson', 'idade':24, 'cidade':'São Paulo'}
    
    while parar != '1':
        os.system('cls')
        titulo('Ex 4 - Verificador e modificador de dados')
        print(f'Informações: {pessoa}\n')
        cat = input('Digite o nome da categoria que quer alterar: ').lower()
        print()

        if verificador(cat) == True:
            try:
                pessoa[cat] = input(f'Digite o(a) novo(a) {cat}: ') if cat != 'idade' else int(input(f"Digite a nova {cat}: "))
                input('Alteração concluída. Digite uma tecla para visualizar ')
                print('', pessoa, '', sep='\n')
            except Exception as e: print(f'Erro: {e}')
        parar = input('Para encerrar, DIGITE 1: ')

    print('Programa Encerrado.\n')

def ex2_5():
    os.system('cls')
    frase = input('Digite a frase desejada: ')
    contagem_palavras = {}
    palavras = frase.split()
    for palavra in palavras: 
        contagem_palavras[palavra] = contagem_palavras.get(palavra, 0) + 1
    print(contagem_palavras)

ex2_1a2()

       