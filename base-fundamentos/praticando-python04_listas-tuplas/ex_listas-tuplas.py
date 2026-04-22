import os

""" Sumário

- Split(): separa a cada termo dentro do parêntes, como um novo item na lista.
"""

def titulo(texto):
    os.system('cls')
    print(texto.upper(), '\n')

def organiza_lista(subtitulo, lista):
    lista_organizada = ''
    quebra_linha = 0
    sub_espacos = len(subtitulo) + 1
    print(f'{subtitulo}')
    for i in lista:
        if i != lista[-1]: lista_organizada += i + ' - '  
        else: lista_organizada += i + '\n'
        if len(lista_organizada) - quebra_linha >= sub_espacos - 5: lista_organizada += '\n'; quebra_linha += len(lista_organizada)
    print(lista_organizada, end = '')
    print()

# Itens no estoque
def ex1():
    titulo('Ex1 - Itens no estoque')
    texto = '------------- Estoque --------------'
    itens = ['detergente', 'frango', 'chocolate', 'açúcar', 'pão', 'arroz', 'feijão', 'abacaxi', 'limão', 'energético']

    organiza_lista(texto, itens)
    item_consulta = input('Digite o item que deseja verificar: ').lower()
    for item in itens:
        if item == item_consulta: print(f'--> Ainda há um estoque de {item} na despensa'); break
        elif item == itens[-1] and item != item_consulta: print(f'--> O item {item_consulta} precisa ser comprado ')
    print()

# Organizando listas
def ex2():
    titulo('Ex2 - Organizando listas')
    notas = [85, 70, 90, 60, 75]
    notas_ordenadas = notas.copy()
    for a in range(len(notas_ordenadas) - 1):
        for b in range(a + 1, len(notas_ordenadas)):
            if notas_ordenadas[a] > notas_ordenadas[b]:
                aux = notas_ordenadas[a]
                notas_ordenadas[a] = notas_ordenadas[b]
                notas_ordenadas[b] = aux
    print(f'Notas originais: {notas}')
    print(f'Notas ordenadas: {notas_ordenadas}')
    print()

# Alura - Organizando listas
def ex2_alura():
    titulo('Ex2 Alura - Organizando listas')
    notas = [85, 70, 90, 60, 75]
    print("Notas originais:", notas)

    notas.sort()
    print("Notas ordenadas:", notas)
    print()

# Cadastro de voluntários
def ex3():
    titulo('Ex3 - Cadastro de voluntários')
    texto = '----- Voluntários Registrados -----'
    voluntarios = []
    nome_voluntario = ''
    
    while True:
        nome_voluntario = input('Digite o nome do voluntário (ou sair pra encerrar): ')
        if nome_voluntario.lower() != 'sair': voluntarios.append(nome_voluntario.capitalize())
        else: break

    titulo('Ex3 - Cadastro de voluntários')
    organiza_lista(texto, voluntarios)
    print()

# Controle de estoque
def ex4_alura():
    titulo('Ex4 Alura- Controle de estoque')
    estoque1 = tuple(input('Produtos do estoque 1 (separados por vírgula): ').split(', '))
    estoque2 = tuple(input('Produtos do estoque 2 (separados por vírgula): ').split(', '))

    estoque_combinado = estoque1 + estoque2

    print(f'\n- Estoque Combinado'); print(*[i for i in estoque_combinado], sep=', ')
    # print(f'\n- Estoque Combinado\n{estoque_combinado}')
    print()

# Lista de convidados
def ex5():
    titulo('Ex5 - Lista de convidados')
    convidados = ['Agda', 'Reinaldo', 'Jhonatas', 'Rafaela', 'Marcos', 'Carla']
    
    texto = '----- Lista de convidados ------'

    while True:
        titulo('Ex5 - Lista de convidados')
        organiza_lista(texto, convidados)
        convidado_novo = input('Digite o nome do novo convidado: ').capitalize()
        posicao = input('Digite a posição na qual deseja inserir o convidado: ')
        if (convidado_novo) == '' or (posicao) == '': 
            if input('\nErro: Algum campo não foi preenchido.\nPressione enter para continuar ou digite sair para parar.\n--> ').lower() == "sair": break
        try:
            posicao = int(posicao) - 1
            convidados.insert(posicao, convidado_novo) if posicao >= 0 else convidados.append()
            if input('Para parar digite - sair: ').lower() == 'sair': break
        except Exception as e: input(f'Erro: {e}\nAperte enter para continuar. ')

    titulo('Ex5 - Lista de convidados')
    organiza_lista(texto, convidados)

    print()

# Inverter ordem da lista
def ex6():
    titulo('Ex6 - Inverter ordem da lista')
    eventos_registrados = ['Encerramento', 'Palestra 3', 'Palestra 2', 'Abertura']
    eventos_registrados.reverse()
    texto = '---- Cronograma do Evento ----'
    organiza_lista(texto, eventos_registrados)

    print()

# Edição de listas
def ex7():
    texto = '--- Lista de classificação ---'
    nomes = ['Jefersom', 'Rafeala', 'Jonatas', 'Ronaldo', 'Aguida']
    while True:
        titulo('Ex7 - Edição de listas')
        organiza_lista(texto, nomes)
        
        nome_errado = input('Digite o nome incorreto: ').capitalize()
        for nome in nomes:
            if nome_errado == nome:
                posicao = nomes.index(nome)
                nomes.pop(posicao)
                nome_correto = input('Digite o nome correto: ').capitalize()
                nomes.insert(posicao, nome_correto)
                break
            if nome == nomes[-1]: input(f'--> Não foi encontrado nenhum(a) {nome_errado} na lista. Pressione enter para continuar.')
            
        titulo('Ex7 - Edição de listas')
        organiza_lista(texto, nomes)
        if input('--> Continuar, pressione enter.\n--> Parar, digite sair e pressione enter.\n--> ').lower() == 'sair': break
        
    print()

# Deletar último pedido
def ex8():
    titulo('Ex8 - Deletar último pedido')
    txt = '-- Lista de pedidos --'
    
    pedidos = list(input('Digite o pedido separado por vírgulas: ').split(', '))
    
    for i in pedidos:
        n = pedidos.index(i)
        pedidos[n] = pedidos[n].capitalize()
    input()

    while True:
        titulo('Ex8 - Deletar último pedido')
        organiza_lista(txt, pedidos)
        try:
            if input('Digite remover para apagar o último item do pedido ou pressione enter para continuar.\n--> ').lower() == 'remover': pedidos.pop()
            else: break
        except Exception as e: input(f'--> Erro: {e}')
    print()

# Média de notas
def ex9_alura():
    txt = '--- Notas da Turma ---'
    titulo_ex = 'Média de notas'
    media = 0

    titulo(f'Ex{ex} - {titulo_ex}')
    try:    
        notas = list(input('Digite as notas dos alunos separadas por vírgula: ').split(', ')) #- 
        notas = [float(nota) for nota in notas] #- Conversão de tipo: string to float
    except Exception as e: print(f'Erro: {e}')
    
    media = sum(notas) / len(notas) #- Método Alura
    """for nota in notas: media += nota #- Como eu fiz
    media = media / len(notas) """
    notas = [str(nota) for nota in notas]
    
    titulo(f'Ex{ex} - {titulo_ex}')
    organiza_lista(txt, notas)
    print(f'Média da turma: {media:.2f}')
    print()

# Registro de dados de alunos
def ex10():
    titulo_ex = 'Registro de dados de alunos'
    titulo(f'Ex{ex} - {titulo_ex}')

    dados = list(input('Digite os dados do aluno no formato - Nome, Idade, Nota - separados por vírgula: ').split(', '))
    print('\n----- Registro de alunos -----\n')

    for i in range(0, len(dados), 3):
        nome, idade, nota = dados[i], int(dados[i + 1]), float(dados[i + 2])
        print(f'Aluno: {nome}', f'Idade: {idade}', f'Nota: {nota}', 18 * '-', sep= '\n')

    #- Meu código
    """ subtrai = 0
    for i in dados:
        if dados.index(i) - subtrai == 0: print(f'Aluno: {i}')
        elif dados.index(i) - subtrai == 1: print(f'Idade: {i}')
        elif dados.index(i) - subtrai == 2: print(f'Nota: {i}')
        if dados.index(i) - subtrai >= 2: subtrai += 3; print(20 * '-') """
    print()

# Printando listas como itens isolados
def ex11():
    titulo_ex = 'Multiplicação com list comprehension'
    titulo(f'Ex{ex} - {titulo_ex}')

    lista = [1, 2, 3, 4]
    print(f'Lista: {lista}')
    print(*[x * 2 for x in lista], '\n')
    try:    
        n = int(input('2^n - Digite o valor do expoente n: ')) 
        print(*[2 ** i for i in range(1, n+1)], sep= ' - ')
    except Exception as e: print(f'Erro: {e}')

# Função sum()
def ex12():
    titulo_ex = 'Soma das Notas'
    titulo(f'Ex{ex} - {titulo_ex}')

    notas = [0, 0, 9.0, 8.0, 5.0, 10.0, 7.0, 7.5, 4.0, 10.0, 7.0, 7.0, 8.0, 8.0, 7.5]
    print(f'Notas da turma: {notas}')
    soma_das_notas = sum(notas)
    print(f'Soma das notas: {soma_das_notas}\n')

# Notas válidas: list comprehension
def ex13():
    titulo_ex = 'Média das notas'
    titulo(f'Ex{ex} - {titulo_ex}')

    notas = [0, 0, 9.0, 8.0, 5.0, 10.0, 7.0, 7.5, 4.0, 10.0, 7.0, 7.0, 8.0, 8.0, 7.5]
    print(f'Notas: {notas}')
            
    notas_validas = [nota for nota in notas if nota > 0]
    print(f'Notas válidas: {notas_validas}')

# Contando elementos em uma lista com count 
def ex14():
    titulo_ex = 'Contando elementos em uma lista com count'
    titulo(f'Ex{ex} - {titulo_ex}')

    notas = [9.0, 8.0, 5.0, 10.0, 7.0, 7.5, 4.0, 10.0, 7.0, 7.0, 8.0, 8.0, 7.5]
    print(f'Notas: {notas}\n')

    qtd_alunos_na_media = notas.count(7.0) + notas.count(7.5) + notas.count(8.0)
    print(f'Quantidade de alunos na média (7 <= nota >= 8): {qtd_alunos_na_media}\n')  

    # qtd_alunos_na_media = 0
    # for nota in notas:
    #     if 7.0 <= nota <= 8.0:
    #         qtd_alunos_na_media += 1
    # print(f'Quantidade de alunos na média (7 <= nota >= 8): {qtd_alunos_na_media}\n')  

# Contando elementos em uma lista com list comprehension 
def ex15():
    titulo_ex = 'Contando elementos em uma lista com list comprehension'
    titulo(f'Ex{ex} - {titulo_ex}')

    notas = [9.0, 8.0, 5.0, 10.0, 7.0, 7.5, 4.0, 10.0, 7.0, 7.0, 8.0, 8.0, 7.5]
    print(f'Notas: {notas}\n')

    qtd_alunos_na_media = sum([7.0 <= nota <= 8.0 for nota in notas])
    print(f'Quantidade de alunos na média (7 <= nota >= 8): {qtd_alunos_na_media}\n')  


#-----------------------------------------------------------------------------------------------------------------------------------------------------------------------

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
            case 4: ex4_alura()
            case 5: ex5()
            case 6: ex6()
            case 7: ex7()
            case 8: ex8()
            case 9: ex9_alura()
            case 10: ex10()
            case 11: ex11()
            case 12: ex12()
            case 13: ex13()
            case 14: ex14()
            case 15: ex15()
            case 21: ex2_alura()
            case 123: break
            case _: print(f'Erro! Exercício não encontrado.')
        escolha = repita

        # - Colocar um try Exception aqui para evitar erros
        if reini == -1: break
        elif reini != -2: reini = abs(int(input("Digite 0 para parar ou qualquer outro número para continuar: ")))

os.system('cls')

# ex = 15; seleciona(ex)

try: ex = int(input('Selecione o exercício desejado: ')); seleciona(ex)
except Exception as e: print(e)