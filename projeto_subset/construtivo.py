def construtivo(alvo, conjunto):

    soma = 0
    selecionados = []

    for numero in conjunto:

        if soma + numero <= alvo:

            soma += numero
            selecionados.append(numero)

    return soma