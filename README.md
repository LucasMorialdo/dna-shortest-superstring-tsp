# Menor Superstring de DNA via TSP e Branch & Bound

Implementação em Python puro do **Problema da Menor Superstring Comum** (*Shortest Common Superstring*) aplicado à reconstrução de sequências de DNA ($\Sigma = \{A, T, G, C\}$), modelado como um **Grafo Direcionado Completo Ponderado** e resolvido exatamente via **Problema do Caixeiro Viajante (TSP)** com **Branch & Bound iterativo**.

Projeto desenvolvido na disciplina de **Algoritmos em Grafos e Otimização** do Bacharelado em **Computação, Inteligência Artificial e Saúde (UFPR)**.

---

## Modelagem Matemática

Dado um conjunto de fragmentos de DNA $F = \{s_1, s_2, \dots, s_n\}$, constrói-se um grafo direcionado completo $G = (V, E)$ onde:

- $v_0$ representa a cadeia vazia ($\varepsilon$), atuando como origem e destino do ciclo hamiltoniano;
- $v_1, \dots, v_n$ representam os fragmentos de DNA;
- $\text{ov}(s_i, s_j)$ é o comprimento do maior **sufixo próprio** de $s_i$ que coincide com um **prefixo** de $s_j$;
- Os pesos das arestas direcionadas são definidos por:

$$
w(v_i, v_j) =
\begin{cases}
|s_i| - \text{ov}(s_i, s_j), & \text{se } i, j \ge 1,\ i \neq j \\
0, & \text{se } i = 0,\ j \ge 1 \\
|s_i|, & \text{se } i \ge 1,\ j = 0
\end{cases}
$$

Com essa formulação, o custo total do ciclo ótimo do TSP a partir de $v_0$ corresponde exatamente ao comprimento da menor superstring que contém todos os fragmentos.

---

## Resultados e Visualizações

| Cenário de Teste | Arquivo | Fragmentos | Concatenação Ingênua | Menor Superstring | Redução |
|---|---|---:|---:|---:|---:|
| 1. Exemplo do Enunciado | `caso_teste_exemplo.txt` | 4 | 27 bases | **16 bases** | **40,7%** |
| 2. Sem Sobreposição | `caso_sem_sobreposicao.txt` | 4 | 12 bases | **12 bases** | 0,0% |
| 3. Fragmentos Aleatórios | `caso_teste_4.txt` | 5 | 33 bases | **15 bases** | **54,5%** |

### Caso 1 — Exemplo do Enunciado (`TAGGCTTAGTTGCTTA`, 16 bases)
![Grafo de Sobreposição - Caso Exemplo](VisualizacaoCasoTesteExemplo.png)

### Caso 2 — Sem Sobreposição (12 bases)
![Grafo de Sobreposição - Caso Sem Sobreposição](VisualizacaoCasoSemSobreposicao.png)

### Caso 3 — Fragmentos Aleatórios (15 bases, redução de 54,5%)
![Grafo de Sobreposição - Caso Aleatório](VisualizacaoCasoTeste4.png)

---

## Como Executar

O projeto utiliza apenas a biblioteca padrão do **Python 3.10+** (sem dependências externas).

### Passando um arquivo de entrada (CLI)
```bash
python app.py caso_teste_exemplo.txt
```

### Modo interativo (ou redirecionamento de entrada)
```bash
python app.py
# ou
python app.py < caso_teste_exemplo.txt
```

Digite uma sequência de DNA (`A`, `T`, `G`, `C`) por linha e informe `0` para finalizar e calcular a menor superstring.

### Executar os testes automatizados
```bash
python -m unittest discover -v
```

---

## Estrutura do Projeto

```text
.
├── app.py                              # Implementação do grafo, sobreposição, Branch & Bound e CLI
├── test_app.py                         # Testes unitários (validação, sobreposição, 3 casos e bordas)
├── caso_teste_exemplo.txt              # Caso 1: exemplo clássico (4 fragmentos -> 16 bases)
├── caso_sem_sobreposicao.txt           # Caso 2: pior caso sem sobreposição (4 fragmentos -> 12 bases)
├── caso_teste_4.txt                    # Caso 3: 5 fragmentos com alta sobreposição (33 -> 15 bases)
├── VisualizacaoCasoTesteExemplo.png    # Grafo e ciclo ótimo do Caso 1
├── VisualizacaoCasoSemSobreposicao.png # Grafo e ciclo ótimo do Caso 2
├── VisualizacaoCasoTeste4.png          # Grafo e ciclo ótimo do Caso 3
├── main.tex                            # Código-fonte LaTeX do relatório técnico
└── Relatorio_Superstring.pdf           # Relatório técnico compilado em PDF
```

---

## Autor

**Lucas Gabriel Alves Morialdo** — [LinkedIn](https://www.linkedin.com/in/lucas-morialdo/) · [GitHub](https://github.com/LucasMorialdo)
