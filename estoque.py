# acerca do controle de estoque:

def retirar_item(estoque, item, quantidade):
    if item in estoque:
         estoque[item] -= quantidade
    return estoque

# sua correção envolve mapear os casos de valor excedente
# ou de item inexistente no estoque, e lançar uma exceção para cada um desses casos,
# apenas permitindo a retirada quando as condições forem atendidas.
def retirar_item_corrigido(estoque, item, quantidade):
    if item not in estoque:
        raise ValueError("Item não existe no estoque")

    if quantidade > estoque[item]:
        raise ValueError("Quantidade indisponível em estoque")

    estoque[item] -= quantidade
    return estoque