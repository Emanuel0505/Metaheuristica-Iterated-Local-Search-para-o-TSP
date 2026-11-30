# Relatório do Projeto Final — ECT2524

**Introdução à Otimização — UFRN**  
**Unidade 2, Opção 1: Metaheurística para o Problema do Caixeiro Viajante (TSP)**

## 1. Integrantes

- [EMANUEL JOÃO DOS SANTOS SILVÉRIO](https://github.com/Emanuel0505)
- [THALES NEWMAN MACEDO DE OLIVEIRA](https://github.com/thalesmacedo095)


## 2. Descrição do problema e da metaheurística



## 3. Método implementado

### Representação e solução inicial


### Busca local: 2-opt


### Perturbação: double-bridge

### Critério de aceitação

### Pseudocódigo do ILS


## 4. Critério de parada e justificativa

Cada execução tem limite de **500 iterações** e não tem limite de tempo configurado (`TEMPO_MAX = None`). A justificativa para a escolha de 500 iterações e para não usar limite de tempo é: [PREENCHER: justificar a escolha considerando o tempo disponível e as quatro instâncias].

## 5. Instâncias

Foram utilizadas quatro instâncias da TSPLIB, do tipo EUC_2D, com distâncias euclidianas arredondadas para o inteiro mais próximo. Os valores de referência são apresentados na tabela.

| Instância | \(n\) | Ótimo de referência |
|---|---:|---:|
| berlin52 | 52 | 7542 |
| kroA100 | 100 | 21282 |
| ch150 | 150 | 6528 |
| kroA200 | 200 | 29368 |

**Fonte:** TSPLIB (Reinelt, Heidelberg).

## 6. Protocolo experimental

Foram realizadas 10 execuções por instância, totalizando 40 execuções. As sementes utilizadas foram os inteiros de 0 a 9, conforme a configuração do código.

Parâmetros utilizados:

- Número máximo de iterações por execução: `MAX_ITER = 500`.
- Limite de tempo por execução: `TEMPO_MAX = None` (sem limite de tempo configurado).
- Sementes: `0, 1, 2, 3, 4, 5, 6, 7, 8, 9`.
- Cidade inicial do vizinho mais próximo: índice `0`.
- Busca local: 2-opt de primeira melhoria com reinício.
- Perturbação: double-bridge.
- Aceitação: aceitar solução com custo menor ou igual ao da solução atual.

Os parâmetros foram fixados antes dos experimentos e não foram ajustados com base nos resultados.

**Máquina utilizada:** processador Intel(R) Core(TM) i5-9300HF @ 2,40 GHz (4 núcleos e 8 processadores lógicos), 15 GiB de RAM, Arch Linux e Python 3.14.10.

## 7. Resultados

### Análise dos resultados


