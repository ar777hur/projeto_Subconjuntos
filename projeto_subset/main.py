import csv

from instancias import INSTANCIAS
from construtivo import construtivo
from hill_climbing import hill_climbing
from simulated_annealing import simulated_annealing
from utils import medir_tempo


resultados = []


for nome, dados in INSTANCIAS.items():

    alvo = dados["alvo"]
    conjunto = dados["conjunto"]

    print("Executando instancia:", nome)

    c, tc = medir_tempo(
        construtivo,
        alvo,
        conjunto
    )

    h, th = medir_tempo(
        hill_climbing,
        alvo,
        conjunto
    )

    sa, tsa = medir_tempo(
        simulated_annealing,
        alvo,
        conjunto
    )

    resultados.append([
        nome,
        alvo,
        c,
        alvo - c,
        h,
        alvo - h,
        sa,
        alvo - sa,
        round(tc, 5),
        round(th, 5),
        round(tsa, 5)
    ])


with open(
    "resultados.csv",
    "w",
    newline="",
    encoding="utf-8"
) as arquivo:

    writer = csv.writer(arquivo)

    writer.writerow([
        "Instancia",
        "Alvo",
        "Construtivo",
        "Dif_C",
        "Hill",
        "Dif_H",
        "Annealing",
        "Dif_SA",
        "Tempo_C",
        "Tempo_H",
        "Tempo_SA"
    ])

    writer.writerows(resultados)


print("\nArquivo resultados.csv criado.")