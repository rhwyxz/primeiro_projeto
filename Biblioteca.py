class Livro:
    def __init__(self, titulo, autor, ano_publicacao, preco, quantidade_estoque,quantidade_compra):
        self.titulo = titulo
        self.autor = autor
        self.ano_publicacao = ano_publicacao
        self.preco = preco
        self.quantidade_estoque = quantidade_estoque
        self.quantidade_compra = quantidade_compra
    def exibir_dados(self):
        print(f"Informações sobre o livro ", self.titulo, self.autor, self.ano_publicacao, self.preço, self.quantidade_estoque)
    def vender (self, quantidade_compra):
        if self.quantidade_compra <= self.quantidade_estoque:
            self.quantidade_estoque -= quantidade_compra
            print(f"Venda realizada com sucesso! Nova quantidade de estoque:", (self.quantidade_estoque), "unidades")
        else :
            print("Erro: Estoque insuficiente para realizar a venda")
    def adicionar_estoque (self, quantidade_compra):
        self.quantidade_estoque <= quantidade_compra
        print(f(quantidade_compra), "unidades adicionadas ao estoque")
        print(f"Novo total em estoque:", (self.quantidade_estoque), "unidades")
        