import os

# LISTA DE PRODUTOS
def lista_produtos():
    os.system('cls')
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
        
        def acrescentar_valor(self, valor):
            self.__valor += valor

        def impressao(self): 
            return "nome:{} valor:{:.2f} quantidade:{}".format(
                self.__nome, self.__valor, self.__quantidade
            )

    def produtos_em_estoque():
        return [
            Produto("Arroz", 10.5, 100),
            Produto("Feijao", 6.5, 80),
            Produto("Refrigerante", 3.0, 120),
            Produto("Cafe", 5.45, 75),
            Produto("Sabao em po", 8.75, 80),
            Produto("Requeijao", 3.5, 76),
            Produto("Leite", 2.5, 132),
            Produto("pao de forma", 2.0, 120),
            Produto("Cafe", 5.45, 75),
            Produto("Caixa de bombom", 6.75, 93),
        ]
    
    def imprimir():
        print(f"{'Produto':<20} {'Valor':>10} {'Quantidade':>12}")
        print("-" * 44)
        for produto in produtos:
            print(
                f"{produto.get_nome():<20} "
                f"R$ {produto.get_valor():>7.2f} "
                f"{produto.get_quantidade():>12}"
            )
    print()
   
    produtos = produtos_em_estoque()
    # -- Lista organizada
    print("\nLISTA DE PRODUTOS")
    imprimir()

    # Parte 1: produtos com quantidade menor que 100
    poucas_qtd = [produto for produto in produtos if produto.get_quantidade() < 100]

    # Parte 2: aumenta em 10% o valor dos produtos abaixo de R$ 10
    [produto.acrescentar_valor(produto.get_valor() * 0.10) for produto in produtos if produto.get_valor() < 10]

    # -- Lista organizada com reajuste
    print("\nLISTA COM REAJUSTE DE PREÇOS (10%)")
    imprimir()

    # -- Lista de baixo estoque
    print(f'\nPRODUTOS COM POUCO ESTOQUE')
    print(*(produto for produto in poucas_qtd), sep= ', ' if poucas_qtd[-1] else print(poucas_qtd[-1]))
    print()
