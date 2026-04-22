import re
import os

def titulo(texto):
    os.system('cls')
    print(texto.upper())
    print('-' * (len(texto) + 1), '\n')

def ex1():
    titulo('EX1 - Lower case')
    produto = input('Digite o nome do produto: ').lower().strip()
    print(f'Nome corrigido: {produto}')
    print()

def ex2():
    titulo('EX2 - Mensagem de boas vindas')
    cliente = input('Digite o nome do cliente: ').capitalize().strip()
    cidade = input('Digite a cidade do cliente: ').capitalize().strip()
    print(f'\nOlá, {cliente}! Bem-vinda ao sistema da cidade de {cidade}')
    print()

def ex3():
    titulo('EX3 - Palavra Chave')
    palavra = 'pneumoultramicroscopicossilicovulcanoconiótico'.capitalize()
    print(f'A palavra possuí: {len(palavra)} letras', f'Primeiras letras: {palavra[:3]}', f'Últimas letras: {palavra[-3:]}\n', sep='\n')

    print('Parabéns! Você acertou! :)') if input('Digite a palavra-chave: ').capitalize() == palavra else print(f'Errado :(. \nA palavra certa é: {palavra}')
    print()

def ex4():
    titulo('EX4 - Verificador de url')
    url = input('Digite a URL para validação: ')
    print('URL válida!') if url.startswith('https://') and url.endswith('.com') else print('URL inválida!')
    print()

def ex5():
    titulo('EX5 - Procura índice')
    entrada = input('Digite a descrição da receita: ')
    try:
        indice = re.search(r'\d+', entrada)
        ''' Código da Alura:
        numero = re.findall(r'\d+', entrada)[0]
        print(f'O número da receita é: {numero}')
        '''
        print(f'O número da receita é: {indice.group()}') if indice != None else print('O número da receita não foi encontrado.')
    except Exception as e: print(f'\nErro: {e}')

    print()

def ex6():
    titulo('EX6 - Substituir palavras')
    texto = input('Digite o texto a ser revisado: ')
    texto = texto.replace(input('Qual palavra deseja substituir? '), input('Qual a nova palavra? '))
    print(f'\n{texto}')

def ex6_alura():
    titulo('EX6 ALURA - Substituir palavras')
    texto = input('Digite o texto a ser revisado: ')

    novo_texto = re.sub(rf'\b{input('Qual palavra deseja substituir? ')}\b', input('Qual a nova palavra? '), texto)
    print(f'\n{novo_texto}')
    print()

def ex7_alura():
    titulo('EX7 ALURA - Validação de nomes')
    nome = input('Digite o nome do cliente para validação: ')
    print('Nome válido!') if re.fullmatch(r'[A-Z][a-zÀ-ÖØ-öø-ÿÇç]*', nome) else print('Nome inválido!')
    print()
    
def ex8():
    titulo('EX8 - Formatação do CPF')
    cpf = input('Digite o CPF no formato XXX.XXX.XXX-XX: ')
    formato = r'\b\d{3}.\d{3}.\d{3}-\d{2}\b'
    resul = re.search(formato, cpf)
    
    print(f'CPF confirmado: {resul.group()}') if resul else print('CPF inválido!')
    print()

def ex9_alura():
    titulo('EX9 alura - Palavras que iniciam com a letra')
    livro = input('Digite o título do livro: ')
    letra = input('Digite a letra inicial para pesquisa: ')
    palavras = re.findall(rf'\b{letra}[a-zà-ÿ]*', livro, re.IGNORECASE)
    print(palavras)
    print()

def ex10_alura():
    titulo('EX10 - Agrupamento de informações')
    print('Exemplo -> Fulano Ciclano - 1973')
    dados = input('Digite o nome completo e o ano de nascimento do paciente: ')
    padrao = r'(\w+) (\w+) - (\d{4})'

    resul = re.search(padrao, dados)

    if resul:
        primeiuro_nome = resul.group(1)
        sobrenome = resul.group(2)
        ano_nasc = resul.group(3)

        print(f'Primeiro Nome: {primeiuro_nome}', f'Sobrenome: {sobrenome}', f'Ano de Nascimento: {ano_nasc}', sep='\n')
    else: print('Formato inválido!')

    print()


ex3()

