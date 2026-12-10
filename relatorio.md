# Relatório do Projeto Final — ECT2524

**Introdução à Otimização — UFRN**  
**Unidade 2, Opção 1: Metaheurística para o Problema do Caixeiro Viajante (TSP)**

## 1. Integrantes

- [EMANUEL JOÃO DOS SANTOS SILVÉRIO](https://github.com/Emanuel0505)
- [THALES NEWMAN MACEDO DE OLIVEIRA](https://github.com/thalesmacedo095)


## 2. Descrição do problema e da metaheurística

O Problema do Caixeiro Viajante (TSP, na sigla em inglês) consiste em encontrar a rota mais curta ou barata possível para visitar um conjunto de cidades exatamente uma vez cada e retornar ao ponto de partida.

Apesar de simples de enunciar, ele é um problema clássico de otimização combinatória computacionalmente difícil (NP-difícil), pois o número de rotas possíveis cresce fatorialmente conforme o número de cidades aumenta.

A Iterated Local Search (ILS) — ou Busca Local Iterada — é uma meta-heurística projetada especificamente para superar a principal limitação de métodos de busca local pura (como o 2-opt): ficar preso em ótimos locais de baixa qualidade.

Em vez de reiniciar a busca do zero a cada iteração (como faz o multi-start), a ILS realiza uma caminhada inteligente pelo espaço de ótimos locais, alterando a solução atual apenas o suficiente para escapar de sua bacia de atração, mas preservando boa parte de sua estrutura já otimizada.

## 3. Método implementado

### Representação e solução inicial

A solução é representada por um vetor de inteiros `s = [c_0, c_1, ..., c_{n-1}]` contendo uma permutação dos índices das `n` cidades, indicando a ordem de visita; o retorno à cidade inicial é implícito (ciclo fechado).

A solução inicial é construída pelo heurístico **Vizinho Mais Próximo (Nearest Neighbor)** a partir da cidade de índice `0`: a cada passo, adiciona-se a cidade não visitada mais próxima da cidade atual (distância euclidiana arredondada), até que todas as cidades estejam no percurso. Em seguida, essa solução inicial é refinada pela busca local 2-opt antes de entrar no laço principal da ILS.

### Busca local: 2-opt

O 2-opt é um algoritmo de refinamento de rota cujo objetivo é eliminar cruzamentos de arestas e encurtar o percurso total de forma iterativa. Nele duas arestas não adjacentes da rota atual são selecionadas e removidas, em seguida o algoritmo reconecta os dois caminhos resultantes da única maneira possível que forma um novo ciclo válido.

### Perturbação: double-bridge

O Double-Bridge (ponte dupla) é um movimento específico de 4-opt (troca de 4 arestas) utilizado como mecanismo de escape quando o 2-opt estagna em um ótimo local. O algoritmo escolhe aleatoriamente quatro arestas distintas da rota, dividindo o ciclo fechado em quatro segmentos contínuos (A, B, C, D). Em seguida, reconecta esses blocos sem inverter nenhum deles, alterando a ordem sequencial para:A -> D -> C -> B

### Critério de aceitação

Adota-se **aceitação gulosa estrita (strict improvement)**: a solução candidata `s_candidata` (resultado da busca local 2-opt sobre a solução perturbada) substitui a solução atual `s_atual` **apenas se** `Custo(s_candidata) < Custo(s_atual)`. Caso contrário, `s_atual` é mantida e o contador de iterações sem melhora é incrementado. Não há aceitação de soluções de custo igual nem critério probabilístico (ex.: Metropolis); a diversificação depende exclusivamente da perturbação Double-Bridge.

### Pseudocódigo do ILS

ALGORITMO Iterated_Local_Search_TSP(Cidades, Max_Iteracoes, Sem_Melhora_Max)
    // 1. Geração da solução inicial e primeiro refinamento
    s_0 <- Construir_Solucao_Inicial(Cidades)       // Ex: Nearest Neighbor
    s_atual <- Busca_Local_2opt(s_0)
    s_melhor <- s_atual
    
    iter <- 0
    iter_sem_melhora <- 0

    // 2. Laço principal da meta-heurística
    ENQUANTO (iter < Max_Iteracoes) E (iter_sem_melhora < Sem_Melhora_Max) FAÇA
        
        // 3. Perturbação: escapa da bacia de atração do ótimo local atual
        s_perturbada <- Perturbacao_Double_Bridge(s_atual)
        
        // 4. Busca Local: leva a solução perturbada até um novo ótimo local
        s_candidata <- Busca_Local_2opt(s_perturbada)
        
        // 5. Critério de Aceitação (neste exemplo, aceitação estritamente gulosa/melhora)
        SE Custo(s_candidata) < Custo(s_atual) ENTÃO
            s_atual <- s_candidata
            
            // Atualiza a melhor solução global encontrada até o momento
            SE Custo(s_atual) < Custo(s_melhor) ENTÃO
                s_melhor <- s_atual
                iter_sem_melhora <- 0
            SENÃO
                iter_sem_melhora <- iter_sem_melhora + 1
            FIM SE
        SENÃO
            iter_sem_melhora <- iter_sem_melhora + 1
        FIM SE
        
        iter <- iter + 1
    FIM ENQUANTO

    RETORNAR s_melhor
FIM ALGORITMO

## 4. Critério de parada e justificativa

Cada execução tem limite de **500 iterações** e não tem limite de tempo configurado (`TEMPO_MAX = None`). A justificativa para a escolha de 500 iterações e para não usar limite de tempo é baseada em três critérios: 
1. **Comparabilidade:** todas as execuções recebem o mesmo esforço de busca em número de iterações, de modo que as diferenças entre sementes refletem a aleatoriedade do método e não um orçamento diferente.
2. **Viabilidade:** cada iteração executa uma busca local 2-opt, cujo custo cresce com o tamanho da instância (cada varredura examina n(n−3)/2 vizinhos). Com 500 iterações, as 40 execuções (4 instâncias × 10 sementes) terminam em tempo razoável na máquina utilizada, inclusive no kroA200, cujo tempo médio por execução foi de 114 segunfos
3. **Reprodutibilidade:** um critério por iterações não depende da carga da máquina no momento da execução, ao contrário de um limite por tempo. Com as sementes fixadas, os resultados são exatamente reproduzíveis.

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

O valor `MAX_ITER = 500` foi definido a priori como um orçamento fixo de busca, escolhido por ser um valor redondo que mantém o tempo total dos experimentos viável. Não proveio da literatura nem de testes preliminares, e não foi ajustado observando resultados de nenhuma instância. O mesmo valor foi usado nas quatro instâncias.

**Máquina utilizada:** processador Intel(R) Core(TM) i5-9300HF @ 2,40 GHz (4 núcleos e 8 processadores lógicos), 15 GiB de RAM, Arch Linux e Python 3.14.10.

## 7. Resultados

| Instância | Best | Média | Desvio | Tempo_Médio(s) | Gap_% |
|:---|:---:|:---:|:---:|:---:|:---:|
| berlin52 | 7542 | 7565.3 | 73.68106948192323 | 3.889213793900035 | 0.0 |
| kroA100 | 21282 | 21337.1 | 62.14937203580134 | 19.809083592299885 | 0.0 |
| ch150 | 6590 | 6638.5 | 39.749912648401576 | 57.379903809700046 | 0.9497549019607843 |
| kroA200 | 29686 | 29872.9 | 126.3746194631044 | 109.51930609049987 | 1.0828112230999727 |

### Análise dos resultados

Analisando os resultados obtidos é possível inferir através dos valores de Gap_% (calculados em relação ao melhor resultado obtido, Best, frente ao ótimo global conhecido) a eficácia dos ciclos de perturbação e busca local da ILS para escapar de ótimos locais, pois nas instâncias berlin52 (custo 7542) e kroA100 (custo 21282), a meta-heurística encontrou exatamente a solução ótima conhecida em suas melhores execuções. Embora nas demais instâncias (ch150 e kroA200) o ótimo global não tenha sido atingido, a aproximação foi de alta qualidade (~1%). O algoritmo não atingiu o ótimo global, mas manteve o GAP em patamares muito baixos: 0,95% na ch150 (6590 contra o ótimo 6528) e 1,08% na kroA200 (29686 contra o ótimo 29368). Esse resultado supera expressivamente os métodos puramente construtivos acompanhados de uma única busca local 2-opt, demonstrando a capacidade de intensificação e diversificação da ILS.

Ao comparar as quatro instâncias em ordem crescente de número de cidades ($n = 52, 100, 150, 200$), observam-se dois comportamentos distintos:

- **Escalabilidade do tempo computacional:** o tempo médio de execução cresce de forma não linear com o tamanho da instância, saltando de 3,89 s na berlin52 para 19,81 s na kroA100, 57,38 s na ch150 e alcançando 109,52 s na kroA200. Como a vizinhança 2-opt possui complexidade quadrática ($O(n^2)$) por varredura e é invocada repetidamente após cada perturbação, dobrar o número de cidades de 100 para 200 elevou o tempo médio em mais de cinco vezes.

- **Estabilidade estatística:** embora o melhor resultado (Best) zere o GAP em berlin52 e kroA100, a coluna Média (7565,3 e 21337,1, respectivamente) mostra que nem todas as execuções convergem para o ótimo global devido à natureza estocástica da perturbação (Double-Bridge). Ainda assim, o coeficiente de variação (razão entre o desvio padrão e a média) permanece reduzido em todas as instâncias — abaixo de 1% em todas elas (variando de ~0,29% na kroA100 a ~0,97% na berlin52) —, o que confirma a robustez e a baixa dispersão dos resultados entre diferentes rodadas.

Por fim, as maiores dificuldades enfrentadas pela metaheurística trabalhada se relacionam majoritariamente com a escalabilidade das instâncias, como por exemplo no custo computacional, em que o tempo médio gasto é de quase dois minutos (~109,5 s) para resolver uma instância de apenas 200 cidades (kroA200), o que indica um gargalo na etapa de refinamento. O crescimento fatorial do espaço de busca em ch150 e kroA200 cria um número muito maior de bacias de atração de ótimos locais. Com o orçamento computacional utilizado, uma única perturbação Double-Bridge seguida de 2-opt torna-se insuficiente para alcançar o vale do ótimo global antes de atingir o critério de parada. Além disso, a diferença entre o valor Best e a Média (especialmente notável na kroA200, com desvio padrão de 126,37) mostra que o algoritmo ainda está sujeito a ficar retido em ótimos locais subótimos dependendo da sequência de perturbações aleatórias sorteadas durante a execução.

