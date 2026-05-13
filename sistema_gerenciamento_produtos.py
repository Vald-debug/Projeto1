lista_produtos = ['celular', 'laptop', 'televisão']

while True:
    print('1. Adicionar produto')
    print('2. Ver produtos cadastrados')
    print('3. Buscar produto')
    print('4. Remover produto')
    print('5. Sair')

    resposta = int(input('O que deseja fazer? '))

    if resposta == 1:
        produto = input('Qual produto deseja adicionar? ').strip().lower()
        if produto in lista_produtos:
            print('Produto já existe na lista')
        else:
            print('produto adicionado com sucesso!')
            lista_produtos.append(produto)

    elif resposta == 2:
        for produto in lista_produtos:
            print(produto)

    elif resposta == 3:
        busca_produto = input('Digite o produto que deseja buscar: ').strip().lower()
        if busca_produto in lista_produtos:
            print('Produto encontrado!')
        else:
            print('Produto não encontrado')

    elif resposta == 4:
        produto_remv = input('Qual produto deseja remover? ').strip().lower()
        if produto_remv in lista_produtos:
            print('Produto excluido com sucesso!')
            lista_produtos.remove(produto_remv)
        else:
            print('Produto não existe na lista')
    
    elif resposta == 5:
        print('Saindo...')
        break

    else:
        print('Resposta inválida, tente novamente')