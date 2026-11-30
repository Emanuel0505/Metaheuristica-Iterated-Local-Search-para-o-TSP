import numpy as np
import time
import random

def custo_rota(dist, rota):
    """Calcula o custo da rota, incluindo o retorno à cidade inicial."""
    n = len(rota)
    total = 0
    for i in range(n):
        total += dist[rota[i]][rota[(i+1)%n]]
    return total

def vizinho_mais_proximo(dados, origem=0):
    """Constrói uma rota gulosa escolhendo a cidade não visitada mais próxima.
    Retorna o custo da rota e a lista de cidades visitadas.
    """
    n, dado = dados['n'], dados['d']
    d = np.copy(dados['d']).astype(float)
    
    inicio = origem
    d[:, origem] = np.inf
    custo = 0
    atual = inicio
    caminho = [atual]
    for i in range(1, n):  
        proxima = np.argmin(d[atual])
        custo += d[atual][proxima]
        d[:, proxima] = np.inf
        atual = proxima
        caminho.append(atual)

    custo += dado[atual][inicio] 
    
    return custo, caminho

def busca_2opt(dados, custo_inicial ,caminho):
    """Melhora a rota com movimentos 2-opt até atingir um ótimo local.
    Retorna a rota, o custo, o número de inversões e o tempo gasto.
    """
    dist = dados['d']
    n = dados['n']
    rota = caminho.copy()
    custo = custo_inicial
    inversoes = 0

    tempo_inicial = time.perf_counter()
    melhorou = True
    while melhorou:
        melhorou = False

        for k in range(2, n-1):
            for i in range(1, n-k+1):
                j = i + k - 1

                a = rota[i-1]
                b = rota[i]
                c = rota[j]
                d = rota[(j+1) % n]

                delta = dist[a][c] + dist[b][d] - dist[a][b] - dist[c][d]
                if (delta < 0) :
                    rota[i:j+1] = rota[i:j+1][::-1]
                    custo = custo + delta
                    inversoes += 1
                    melhorou = True
                    break
            if melhorou:
                break

    tempo = time.perf_counter() - tempo_inicial
    return  rota, custo, inversoes, tempo

def double_bridge(rota):
    """Perturba a rota com um movimento double-bridge, mantendo suas cidades."""
    n = len(rota)
    p1, p2, p3 = sorted(random.sample(range(1, n), 3))
    A, B, C, D = rota[:p1], rota[p1:p2], rota[p2:p3], rota[p3:]
    return A + D + C + B

def ils(dados, rota_inicial, max_iter=500, tempo_max=None, semente=0):
    """Executa ILS combinando perturbações double-bridge e busca 2-opt.
    Retorna a melhor rota, seu custo e o tempo total de execução.
    """
    random.seed(semente)
    dist = dados["d"]
    t0 = time.perf_counter()

    s = list(rota_inicial)
    c = custo_rota(dist, s)
    s, c, _, _ = busca_2opt(dados, c, s)
    melhor, c_melhor = s.copy(), c

    # 2) laço principal
    for _ in range(max_iter):
        if tempo_max is not None and time.perf_counter() - t0 >= tempo_max:
            break

        s2 = double_bridge(s)                       
        c2 = custo_rota(dist, s2)                   
        s2, c2, _, _ = busca_2opt(dados, c2, s2)    

        if c2 <= c:                                 
            s, c = s2, c2
            if c < c_melhor:
                melhor, c_melhor = s.copy(), c

    
    assert c_melhor == custo_rota(dist, melhor), "custo acumulado != custo recalculado"
    return melhor, c_melhor, time.perf_counter() - t0