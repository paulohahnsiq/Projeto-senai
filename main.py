lista_itens = []
while True:
    print("--- BIRMIGHAN CAFETERIA ---")
    print("1. Cadastrar")
    print("2. Listar")
    print("3. Excluir")

    opcao = int(input("Escolha uma opção: "))

    match opcao:
        case 1:
            nome_input = input("Digite o nome do item: ")
            valor_input = float(input("Digite o valor do item: "))
            tamanho_input = input("Digite o tamanho do item (Ex. P, M, G): ")
            id_input = input("Digite o ID do item: ")
            
            novo_item = {
                "ID": tamanho_input,
                "Nome": nome_input,
                "Valor": valor_input,
                "Tamanho": tamanho_input
            }
            lista_itens.append(novo_item)
            print("Item Cadastrado com sucesso!")
        case 2:
            print(lista_itens)
        case 3:
            nome = input('Digite o nome do item que deseja remover: ')
            for i in lista_itens:
                if ['nome'] == nome:
                    lista_itens.remove(nome)