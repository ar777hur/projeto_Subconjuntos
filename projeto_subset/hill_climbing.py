import random


def gerar_solucao_inicial(alvo, conjunto):

    soma = 0
    solucao = []

    numeros = conjunto.copy()
    random.shuffle(numeros)

    for n in numeros:

        if soma + n <= alvo:
            soma += n
            solucao.append(n)

    return solucao


def hill_climbing(alvo, conjunto, iteracoes=2000):

    atual = gerar_solucao_inicial(alvo, conjunto)
    melhor_soma = sum(atual)

    for _ in range(iteracoes):

        candidato = atual.copy()

        fora = [x for x in conjunto if x not in candidato]

        if not fora:
            break

        adicionar = random.choice(fora)

        if melhor_soma + adicionar <= alvo:

            candidato.append(adicionar)

            nova_soma = sum(candidato)

            if nova_soma > melhor_soma:

                atual = candidato
                melhor_soma = nova_soma

    return melhor_soma