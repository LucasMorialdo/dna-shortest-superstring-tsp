import argparse
from pathlib import Path

BASES_VALIDAS = set("ATGC")


def validar_sequencia(sequencia: str) -> bool:
    """Verifica se a sequência não é vazia e contém apenas bases válidas (A, T, G, C)."""
    return bool(sequencia) and set(sequencia).issubset(BASES_VALIDAS)


def calculaSobreposicao(u: str, v: str) -> int:
    """Retorna o comprimento do maior sufixo próprio de u que também é prefixo de v."""
    # O sufixo próprio exclui a palavra inteira, portanto o limite superior é len(u) - 1.
    tamanho = min(len(u) - 1, len(v))

    for i in range(tamanho, 0, -1):
        if u[-i:] == v[:i]:
            return i

    return 0


class Grafo:
    """Grafo direcionado completo ponderado para redução da Menor Superstring ao TSP."""

    def __init__(self):
        # Vértice 0 representa a cadeia vazia (ponto de partida e retorno do Caixeiro Viajante)
        self.vertices: list[str] = [""]
        self.tamanho: int = len(self.vertices)
        # Matriz de adjacência ponderada armazenando o custo de transição entre vértices
        self.pesos: list[list[int]] = []

    def adicionarVertice(self, u: str, verbose: bool = True) -> bool:
        """Adiciona uma sequência de DNA como vértice do grafo, evitando duplicatas."""
        if u not in self.vertices:
            self.vertices.append(u)
            self.tamanho += 1
            if verbose:
                print(f"Vértice {u} adicionado")
            return True

        if verbose:
            print(f"Vértice {u} já existe no grafo!!")
        return False

    def inicializarMatrizPesos(self) -> None:
        """Calcula a matriz de pesos w(v_i, v_j) = |s_i| - ov(s_i, s_j) do grafo completo."""
        tamanho = self.tamanho
        self.pesos = [[0] * tamanho for _ in range(tamanho)]

        for i in range(1, tamanho):
            self.pesos[i][0] = len(self.vertices[i])
            for j in range(1, tamanho):
                if i != j:
                    self.pesos[i][j] = len(self.vertices[i]) - calculaSobreposicao(
                        self.vertices[i], self.vertices[j]
                    )

    def resolverCaixeiroViajanteIterativo(self) -> tuple[list[int], int]:
        """Resolve o TSP exatamente via Branch & Bound iterativo, retornando (caminho, custo).

        Baseado em:
        https://towardsdev.com/traveling-salesman-problem-branch-and-bound-solution-c042d1a2c36d
        """
        n = self.tamanho
        if n <= 1:
            return [0], 0

        melhorCaminho: list[int] | None = None
        melhorCusto: float = float("inf")

        # Elementos da pilha: (vértice atual, caminho percorrido, conjunto visitado, custo acumulado)
        stack: list[tuple[int, list[int], set[int], int]] = [(0, [0], {0}, 0)]

        while stack:
            verticeAtual, caminhoAtual, visitadosAtual, custoAtual = stack.pop()

            # Caso base: todos os vértices foram visitados; fecha o ciclo retornando ao vértice 0
            if len(caminhoAtual) == n:
                custoTotal = custoAtual + self.pesos[verticeAtual][0]
                if custoTotal < melhorCusto:
                    melhorCusto = custoTotal
                    melhorCaminho = caminhoAtual + [0]
            else:
                naoVisitados = set(range(1, n)) - visitadosAtual

                for proximo in naoVisitados:
                    custo = custoAtual + self.pesos[verticeAtual][proximo]

                    # Poda (Bound): descarta ramificações que já não superam o melhor custo atual
                    if custo < melhorCusto:
                        caminho = caminhoAtual + [proximo]
                        visitados = visitadosAtual | {proximo}
                        stack.append((proximo, caminho, visitados, custo))

        return melhorCaminho or [0], int(melhorCusto)

    def verificaSuperstring(self, caminhoOtimo: list[int]) -> str:
        """Reconstrói a superstring percorrendo os vértices na ordem do ciclo ótimo."""
        if len(caminhoOtimo) < 3:
            return ""

        # O índice 0 e o último índice correspondem ao vértice vazio de início/retorno do ciclo
        superstring = self.vertices[caminhoOtimo[1]]
        for i in range(1, len(caminhoOtimo) - 2):
            substringU = self.vertices[caminhoOtimo[i]]
            tamanho = len(substringU) - self.pesos[caminhoOtimo[i]][caminhoOtimo[i + 1]]
            # O prefixo sobreposto é "fatiado" para concatenar apenas o sufixo excedente
            substringV = self.vertices[caminhoOtimo[i + 1]][tamanho:]
            superstring += substringV

        return superstring


def carregar_sequencias_arquivo(caminho_arquivo: Path) -> list[str]:
    """Lê sequências de DNA de um arquivo texto (uma por linha, encerrando opcionalmente em '0')."""
    sequencias: list[str] = []
    with caminho_arquivo.open(encoding="utf-8-sig") as arquivo:
        for linha in arquivo:
            entrada = linha.strip().upper()
            if entrada == "0":
                break
            if not entrada:
                continue
            if not validar_sequencia(entrada):
                raise ValueError(
                    f"Sequência inválida no arquivo '{caminho_arquivo}': '{entrada}'. "
                    "Use apenas A, T, G ou C."
                )
            sequencias.append(entrada)
    return sequencias


def ler_sequencias_interativo() -> list[str]:
    """Lê sequências de DNA via entrada padrão até receber '0' ou EOF."""
    sequencias: list[str] = []
    print(
        "Digite sequências de bases nitrogenadas (ATGC), "
        "ou 0 para parar de adicionar vértices e calcular a superstring."
    )

    while True:
        try:
            entrada = input("Digite a sequência: ").strip().upper().replace("\ufeff", "")
        except EOFError:
            break

        if entrada == "0":
            break

        if not validar_sequencia(entrada):
            print("A sequência contém caracteres inválidos!! Use apenas A, T, G ou C.\n")
            continue

        sequencias.append(entrada)

    return sequencias


def main() -> None:
    parser = argparse.ArgumentParser(
        description=(
            "Resolve o Problema da Menor Superstring para fragmentos de DNA (ATGC) "
            "via redução ao Problema do Caixeiro Viajante (TSP) com Branch & Bound."
        )
    )
    parser.add_argument(
        "arquivo",
        nargs="?",
        type=Path,
        help="Caminho opcional para arquivo texto com os fragmentos de DNA (um por linha).",
    )
    args = parser.parse_args()

    sequencias = (
        carregar_sequencias_arquivo(args.arquivo)
        if args.arquivo is not None
        else ler_sequencias_interativo()
    )

    if not sequencias:
        print("Nenhuma sequência válida foi informada.")
        return

    grafo = Grafo()
    for seq in sequencias:
        grafo.adicionarVertice(seq)

    grafo.inicializarMatrizPesos()
    caminho, custo = grafo.resolverCaixeiroViajanteIterativo()
    superstring = grafo.verificaSuperstring(caminho)

    soma_ingenua = sum(len(v) for v in grafo.vertices[1:])
    reducao = ((soma_ingenua - custo) / soma_ingenua) * 100

    print("\nResultado")
    print(f"Melhor caminho de vértices: {caminho}")
    print(f"Concatenação ingênua: {soma_ingenua} bases")
    print(f"Custo total (tamanho da menor superstring): {custo} bases (redução de {reducao:.1f}%)")
    print(f"Superstring final: {superstring}")
    print(
        "O tamanho da superstring obtida bate com o custo total dado pelo problema do caixeiro? "
        f"{len(superstring) == custo}"
    )


if __name__ == "__main__":
    main()
