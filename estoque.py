# Lista de dicionários usada para guardar vários produtos com nome, quantidade e preço

produtos = [
    {"nome": "Arroz", "quantidade": 20, "preco": 25.90},
    {"nome": "Feijao", "quantidade": 15, "preco": 8.50},
    {"nome": "Macarrao", "quantidade": 30, "preco": 4.99}
]

while True:
    print("=== MENU DO SISTEMA DE ESTOQUE ===")
    print("1 - Visualizar Estoque Atual")
    print("2 - Registrar Entrada de Produto")
    print("3 - Registrar Saída de Produto")
    print("4 - Sair do Sistema")

    opcao_escolhida = input("Digite a opção desejada: ")

    if opcao_escolhida == "1":
        print("=== ESTOQUE ATUAL ===")

        for produto in produtos:
            print(f"Nome: {produto['nome']}")
            print(f"Quantidade: {produto['quantidade']}")
            print(f"Preço: R$ {produto['preco']:.2f}")
            print("----------------------")

    elif opcao_escolhida == "2":
        nome_produto = input("Digite o nome do produto: ")

        # Converte a quantidade digitada de string para int
        quantidade_entrada = int(input("Digite a quantidade de entrada: "))

        produto_encontrado = False

        for produto in produtos:
            if produto["nome"] == nome_produto:
                produto["quantidade"] += quantidade_entrada
                produto_encontrado = True
                print("Entrada registrada com sucesso.")
                break

        if produto_encontrado == False:
            print("Produto não encontrado.")

    elif opcao_escolhida == "3":
        nome_produto = input("Digite o nome do produto: ")

        # Converte a quantidade digitada de string para int
        quantidade_saida = int(input("Digite a quantidade de saída: "))

        produto_encontrado = False

        for produto in produtos:
            if produto["nome"] == nome_produto:
                produto_encontrado = True

                # Verifica se existe quantidade suficiente antes de retirar do estoque
                if produto["quantidade"] >= quantidade_saida:
                    produto["quantidade"] -= quantidade_saida
                    print("Saída registrada com sucesso.")
                else:
                    print("Estoque insuficiente.")

                break

        if produto_encontrado == False:
            print("Produto não encontrado.")

    elif opcao_escolhida == "4":
        print("Saindo do sistema...")
        break

    else:
        print("Opção inválida. Tente novamente.")