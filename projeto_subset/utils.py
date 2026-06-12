import time


def medir_tempo(funcao, alvo, conjunto):

    inicio = time.time()

    resultado = funcao(alvo, conjunto)

    fim = time.time()

    return resultado, (fim - inicio)