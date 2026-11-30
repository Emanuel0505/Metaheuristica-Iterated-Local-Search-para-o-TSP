from .ler_dado import ler_tsp
from .solver import vizinho_mais_proximo,ils
import numpy as np
import os
import pandas as pd


SEMENTES = list(range(10))
MAX_ITER = 500          
TEMPO_MAX = None        
OTIMOS = {"berlin52": 7542, "kroA100": 21282, "ch150": 6528, "kroA200": 29368}
CAMINHO = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "dados"))


linhas = []
for nome, otimo in OTIMOS.items():
    dados = ler_tsp(os.path.join(CAMINHO, f"{nome}.tsp"))
    _, rota0 = vizinho_mais_proximo(dados)

    custos, tempos = [], []
    for sem in SEMENTES:
        _, c, t = ils(dados, rota0, MAX_ITER, TEMPO_MAX, sem)
        custos.append(c)
        tempos.append(t)
        print(f"{nome} semente={sem} custo={c} tempo={t:.1f}s")

    best = min(custos)
    linhas.append({
        "instancia": nome,
        "best": best,
        "media": np.mean(custos),
        "desvio": np.std(custos, ddof=1),
        "tempo_medio_s": np.mean(tempos),
        "gap_%": (best - otimo) / otimo * 100,
    })

tabela = pd.DataFrame(linhas).round(2)
print(tabela)
tabela.to_csv(os.path.join("codigo","resultados.csv"), index=False)