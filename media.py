# para evitar erros no caso de divisão por zero e lista vazia, adicionei
# um condicional que valida a entrada da função.

def calcular_media(notas):
    if not notas:
        return 0
    soma = 0
    for n in notas:
        soma += n
    return soma / len(notas)

media = calcular_media([1, 1, 0])
print(media)