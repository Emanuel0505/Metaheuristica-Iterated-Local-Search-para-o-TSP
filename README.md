# Metaheuristica-Iterated-Local-Search-para-o-TSP

Implementação de uma metaheurística Iterated Local Search (ILS) para o
Problema do Caixeiro Viajante (TSP), com busca local 2-opt e perturbação
double-bridge.

## Requisitos

- Python (os experimentos registrados no relatório foram executados com Python
  3.14.10).
- As dependências listadas em [`requirements.txt`](requirements.txt), incluindo
  NumPy, SciPy, pandas e tsplib95.

Na raiz do repositório, crie e ative um ambiente virtual e instale as
dependências:
### No Linux:
```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```
### No Windows:
```bash
python -m venv .venv
source .venv\Scripts\activate
python -m pip install -r requirements.txt
```

## Executar e reproduzir os resultados

Execute o comando abaixo **a partir da raiz do repositório**:

```bash
python -m codigo.main
```

O programa carrega as instâncias em `dados/`, constrói uma solução inicial por
vizinho mais próximo e executa o ILS para `berlin52`, `kroA100`, `ch150` e
`kroA200`. Para cada instância, são feitas 10 execuções com sementes de 0 a 9,
até 500 iterações por execução e sem limite de tempo. O programa imprime no
terminal o custo e o tempo de cada execução, além de uma tabela-resumo, e grava
essa tabela em [`codigo/resultados.csv`](codigo/resultados.csv), substituindo
o arquivo a cada execução.

A tabela contém o melhor custo, a média e o desvio-padrão amostral dos custos,
o tempo médio e o gap percentual em relação ao ótimo de referência. Os custos
podem ser reproduzidos com as mesmas versões do código e das dependências; os
tempos variam conforme a máquina e a carga do sistema.

## Arquivos principais

- [`codigo/main.py`](codigo/main.py): configura e executa os experimentos, calcula as
  estatísticas e salva o CSV.
- [`codigo/solver.py`](codigo/solver.py): implementa o vizinho mais próximo, a busca local 2-opt,
  a perturbação double-bridge e o ILS.
- [`codigo/ler_dado.py`](codigo/ler_dado.py): carrega arquivos TSPLIB e calcula a matriz de
  distâncias euclidianas arredondadas.
- [`dados/`](dados/): instâncias TSP usadas nos experimentos.
- [`relatorio.md`](relatorio.md): relatório e parâmetros experimentais.
- [`slide.pdf`](slide.pdf): Slide para apresentação do trabalho. [slide no canva](https://canva.link/orxxplflgqzyndj)