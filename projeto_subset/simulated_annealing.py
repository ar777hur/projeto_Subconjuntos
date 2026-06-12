import random
import math


def simulated_annealing(
    alvo,
    conjunto,
    temperatura=1000,
    resfriamento=0.95,
    minimo=0.1
):

    atual = []
    soma_atual = 0

    melhor = []
    melhor_soma = 0

    while temperatura > minimo:

        candidato = atual.copy()

        fora = [x for x in conjunto if x not in candidato]

        if fora:

            numero = random.choice(fora)

            if soma_atual + numero <= alvo:

                candidato.append(numero)

        soma_candidato = sum(candidato)

        diferenca = soma_candidato - soma_atual

        if diferenca > 0:

            atual = candidato
            soma_atual = soma_candidato

        else:

            probabilidade = math.exp(
                diferenca / temperatura
            )

            if random.random() < probabilidade:

                atual = candidato
                soma_atual = soma_candidato

        if soma_atual > melhor_soma:

            melhor = atual.copy()
            melhor_soma = soma_atual

        temperatura *= resfriamento

    return melhor_soma