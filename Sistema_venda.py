class Produto:
    def __init__(self, nome, preco):
        self.nome = nome
        self.preco = preco
 
    def exibir(self):
        print(f"  Nome: {self.nome} | Preco: R$ {self.preco:.2f}")
 
 
produtos = []
 
 
def converter_preco(valor_str):
    valor_str = valor_str.strip().replace(" ", "")
    if "," in valor_str and "." in valor_str:
        valor_str = valor_str.replace(".", "").replace(",", ".")
    elif "," in valor_str:
        valor_str = valor_str.replace(",", ".")
    else:
        valor_str = valor_str.replace(".", "")
        if not valor_str:
            raise ValueError
    return float(valor_str)
 
 
def cadastrar_produto():
    print("\n--- Cadastrar Produto ---")
    nome = input("Digite o nome do produto: ").strip()
 
    if not nome:
        print("Nome invalido. O nome nao pode estar vazio.")
        return
 
    try:
        preco = converter_preco(input("Digite o preco do produto: R$ "))
        if preco < 0:
            print("Preco invalido. O preco nao pode ser negativo.")
            return
    except ValueError:
        print("Entrada invalida! Digite um valor numerico para o preco.")
        return
 
    novo_produto = Produto(nome, preco)
    produtos.append(novo_produto)
    print(f"Produto '{nome}' cadastrado com sucesso!")
 
 
def listar_produtos():
    print("\n--- Lista de Produtos ---")
 
    if not produtos:
        print("Nenhum produto cadastrado ainda.")
        return
 
    for i, produto in enumerate(produtos):
        print(f"  [{i}] ", end="")
        produto.exibir()
 
 
def comprar_produto():
    print("\n--- Comprar Produto ---")
 
    if not produtos:
        print("Nenhum produto disponivel para compra. Cadastre um produto primeiro.")
        return
 
    listar_produtos()
 
    while True:
        try:
            indice = int(input("\nDigite o numero do produto desejado: "))
            produto = produtos[indice]
            break
        except ValueError:
            print("Entrada invalida! Digite um numero inteiro.")
        except IndexError:
            print("Indice inexistente! Escolha um numero da lista.")
 
    while True:
        try:
            quantidade = int(input(f"Digite a quantidade de '{produto.nome}': "))
            if quantidade <= 0:
                print("Quantidade invalida. Deve ser maior que zero.")
            else:
                break
        except ValueError:
            print("Entrada invalida! Digite um numero inteiro para a quantidade.")
 
    total = produto.preco * quantidade
 
    print(f"\n  Produto : {produto.nome}")
    print(f"  Preco   : R$ {produto.preco:.2f}")
    print(f"  Qtd.    : {quantidade}")
    print(f"  Total   : R$ {total:.2f}")
 
    if total >= 100:
        print("  Desconto disponivel!")
    else:
        print("  Sem desconto.")
 
 
def exibir_menu():
    print("\n=============================")
    print("  Sistema de Cadastro e Compra")
    print("=============================")
    print("  1 - Cadastrar produto")
    print("  2 - Listar produtos")
    print("  3 - Comprar produto")
    print("  4 - Sair")
    print("-----------------------------")
 
 
def main():
    print("\nBem-vindo ao Sistema de Cadastro e Compra!")
 
    while True:
        exibir_menu()
 
        try:
            opcao = int(input("Escolha uma opcao: "))
        except ValueError:
            print("Opcao invalida! Digite um numero entre 1 e 4.")
            continue
 
        if opcao == 1:
            cadastrar_produto()
        elif opcao == 2:
            listar_produtos()
        elif opcao == 3:
            comprar_produto()
        elif opcao == 4:
            print("\nObrigado por usar o sistema. Ate logo!")
            break
        else:
            print("Opcao invalida! Escolha entre 1 e 4.")
 
 
if __name__ == "__main__":
    main()
 