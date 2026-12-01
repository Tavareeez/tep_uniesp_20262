"""
Prova P1 - Tópicos Essenciais para Programação (parte Python)

INSTRUÇÕES
- Responda apenas nos locais indicados (variável `resposta_1` e função `contar_palavras`).
- Não altere o enunciado nem a função `_testes`.
- Para conferir sua solução, execute o arquivo:  python prova_p1.py
- Ao terminar, salve como  prova_p1_SEUNOME.py  e envie o arquivo.
"""

NOME = "Pedro Henrique Tavares Diniz"       # preencha com seu nome completo
MATRICULA = "2026211510470"  # preencha com sua matrícula


# ---------------------------------------------------------------------------
# QUESTÃO 1
#
# Explique, com suas palavras, a diferença entre os laços `for` e `while`
# em Python. Diga em que situação é mais indicado usar cada um e mostre um
# pequeno trecho de código com um exemplo de cada laço.
# ---------------------------------------------------------------------------

resposta_1 = """
O `for` percorre uma sequência (lista, string, range...) e repete o bloco
uma vez para cada item. Ele é indicado quando eu já sei sobre o que vou
repetir ou quantas vezes, por exemplo, passar por todos os nomes de uma lista.

    frutas = ["maçã", "banana", "uva"]
    for fruta in frutas:
        print(fruta)

O `while` repete o bloco enquanto uma condição for verdadeira. Ele é
indicado quando não sei de antemão quantas repetições serão necessárias,
por exemplo, pedir uma senha até o usuário acertar ou contar até atingir
um limite.

    contador = 1
    while contador <= 3:
        print(contador)
        contador += 1   # sem isso o laço nunca termina

Resumindo: for = repetir para cada item; while = repetir enquanto a
condição for verdadeira (e preciso cuidar para ela virar falsa em algum
momento, senão vira laço infinito).
"""


# ---------------------------------------------------------------------------
# PROBLEMA 1
#
# Implemente a função `contar_palavras`, que recebe um texto (string) e
# devolve um dicionário com a quantidade de vezes que cada palavra aparece
# nele.
#
# Exemplo:
#   contar_palavras("Olá, mundo! Olá Python.")
#   -> {"olá": 2, "mundo": 1, "python": 1}
#
# Regras:
#   - A contagem não diferencia maiúsculas de minúsculas ("Sol" e "sol"
#     são a mesma palavra). As chaves do dicionário ficam em minúsculas.
#   - Os sinais de pontuação  . , ; ! ?  não fazem parte das palavras e
#     devem ser ignorados.
#   - Pode haver mais de um espaço entre as palavras.
#   - Se o texto for vazio, devolva um dicionário vazio.
#
# Serão avaliados: a lógica, o tratamento dos casos especiais e a clareza
# do código.
# ---------------------------------------------------------------------------

def contar_palavras(texto):
    contagem = {}

    # deixa tudo minúsculo e troca a pontuação por espaço
    texto = texto.lower()
    for sinal in ".,;!?":
        texto = texto.replace(sinal, " ")

    # split() sem argumento já ignora espaços repetidos
    for palavra in texto.split():
        if palavra in contagem:
            contagem[palavra] += 1
        else:
            contagem[palavra] = 1

    return contagem


# ---------------------------------------------------------------------------
# TESTES (não altere esta parte)
# ---------------------------------------------------------------------------

def _testes():
    assert contar_palavras("Olá, mundo! Olá Python.") == {"olá": 2, "mundo": 1, "python": 1}, "Falhou: pontuação"
    assert contar_palavras("Sol sol SOL") == {"sol": 3}, "Falhou: maiúsculas e minúsculas"
    assert contar_palavras("a b a, b. a!") == {"a": 3, "b": 2}, "Falhou: contagem"
    assert contar_palavras("muitos    espaços   aqui") == {"muitos": 1, "espaços": 1, "aqui": 1}, "Falhou: espaços repetidos"
    assert contar_palavras("") == {}, "Falhou: texto vazio"
    print("Todos os testes passaram!")


if __name__ == "__main__":
    _testes()
