import os

# ORDENANDO LISTAS
def listas_ordenadas():
    os.system('cls')
    # Lista númerica
    numeros = [4, 2, 6, 1, 3]
    numeros_ordenados = sorted(numeros)
    print(f'Lista de números: {numeros}\nLista de números ordenada: {numeros_ordenados}\n')
    # Lista de Strings
    palavras = ['Chocolate', 'Biscoito', 'Café', 'Suco', 'Feijão', 'Arroz']
    palavras_ordenadas = sorted(palavras)
    print(f'Lista de Palavras: {palavras}\nLista de palavras ordenadas: {palavras_ordenadas}\n')


def objetos_ordenados():
    os.system('cls')

    class Produto(object):
        def __init__(self, nome, valor):
            self.__nome = nome
            self.__valor = valor

        def __repr__(self):
            return "nome:%s valor:%s" % (self.__nome, self.__valor)

        def get_nome(self):
            return self.__nome

        def get_valor(self):
            return self.__valor

    def lista_produtos():
        return [
            Produto('Chocolate', 3.45),
            Produto('Biscoito', 2.49),
            Produto('Cafe', 3.45),
            Produto('Suco', 4.3),
            Produto('Feijao', 10.0),
            Produto('Arroz', 8.5)
        ]

    produtos = lista_produtos()
    produtos_ordenados_valor = sorted(produtos, key=Produto.get_valor)
    produtos_ordenados_valor_decrescente = sorted(produtos, key=Produto.get_valor, reverse= True)
    produtos_ordenados_nome = sorted(produtos, key=Produto.get_nome)
    produtos_ordenados_nome_decrescente = sorted(produtos, key=Produto.get_nome, reverse= True)

    print(
        f'LISTA DE PRODUTOS\n{produtos}\n\n'
        f'LISTA ORDENADA - VALOR\n{produtos_ordenados_valor}\n\n'
        f'LISTA ORDENADA - VALOR DECRESCENTE\n{produtos_ordenados_valor_decrescente}\n\n'
        f'LISTA ORDENADA - NOME\n{produtos_ordenados_nome}\n\n'
        f'LISTA ORDENADA - NOME DECRESCENTE\n{produtos_ordenados_nome_decrescente}\n\n'
        )

