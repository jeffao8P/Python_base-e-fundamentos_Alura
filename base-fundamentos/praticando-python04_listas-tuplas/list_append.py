import os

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

"""produtos = [
    Produto("Chocolate", 4.35),
    Produto("Refrigerante", 3.75),
    Produto("Feijao", 10.5),
]"""

chocolate = Produto("Chocolate", 4.35)
refrigerante = Produto("Refrigerante", 3.75)
feijao = Produto("Feijao", 10.5)

produtos = [chocolate, refrigerante, feijao]

# --> START
os.system('cls')
print("Lista inicial:")
print(produtos)

# append: adiciona UM objeto completo
produto4 = Produto("Queijo", 4.25)
produtos.append(produto4)

print("\nDepois do append:")
print(produtos)

# extend com um objeto puro gera erro
# produtos.extend(produto4)
# TypeError: 'Produto' object is not iterable

# extend com uma lista contendo o objeto funciona
produtos = [chocolate, refrigerante, feijao]
produto5 = Produto("Queijo", 4.25)
produtos.extend([produto5])

print("\nDepois do extend com uma lista:")
print(produtos)

# append com uma lista: adiciona a lista inteira como um item
produto_novo1 = Produto("suco natural", 4.5)
produto_novo2 = Produto("pao de forma", 3.0)
produtos_novos = [produto_novo1, produto_novo2]

produtos.append(produtos_novos)

print("\nDepois do append com uma lista:")
print(produtos)

# Removendo a lista inteira adicionada pelo append
produtos.pop()

# extend com uma lista: adiciona cada produto separadamente
produtos.extend(produtos_novos)

print("\nDepois do extend com vários produtos:")
print(produtos)

# Diferença com strings
palavras_append = []
palavras_append.append("chocolate")

palavras_extend = []
palavras_extend.extend("chocolate")

print("\nappend com string:")
print(palavras_append)

print("\nextend com string:")
print(palavras_extend, '\n')