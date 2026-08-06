"""
Contador de Palavras

Programa que le um arquivo de texto (.txt) e mostra estatisticas sobre
ele: quantas palavras tem, quais palavras mais aparecem, quantas linhas
tem, etc.

Como funciona:
1. Pedimos o nome de um arquivo .txt para o usuario.
2. Lemos o conteudo inteiro do arquivo.
3. Quebramos o texto em palavras separadas (usando .split()).
4. Para cada palavra, contamos quantas vezes ela aparece, guardando isso
   em um dicionario: {"python": 5, "codigo": 3, ...}
5. Ordenamos esse dicionario para descobrir as palavras mais comuns.
"""

import string


def ler_arquivo(caminho):
    """Le o conteudo de um arquivo de texto e devolve como uma string.
    Se o arquivo nao existir, devolve None."""
    try:
        with open(caminho, "r", encoding="utf-8") as arquivo:
            return arquivo.read()
    except FileNotFoundError:
        return None


def limpar_palavra(palavra):
    """Remove pontuacao de uma palavra e deixa tudo em minusculo,
    para que 'Python,' e 'python' sejam contados como a mesma palavra."""
    palavra = palavra.lower()
    for sinal_de_pontuacao in string.punctuation:
        palavra = palavra.replace(sinal_de_pontuacao, "")
    return palavra


def contar_palavras(texto):
    """Recebe o texto inteiro e devolve um dicionario no formato
    {"palavra": quantidade_de_vezes_que_aparece}."""
    contagem = {}

    for palavra_bruta in texto.split():
        palavra = limpar_palavra(palavra_bruta)

        if palavra == "":
            continue  # ignora strings vazias que sobraram da limpeza

        if palavra in contagem:
            contagem[palavra] += 1
        else:
            contagem[palavra] = 1

    return contagem


def palavras_mais_comuns(contagem, quantidade=10):
    """Devolve uma lista com as N palavras que mais aparecem,
    ordenadas da que mais aparece para a que menos aparece."""
    # sorted() com key=lambda ordena o dicionario pelos valores (as contagens)
    itens_ordenados = sorted(contagem.items(), key=lambda item: item[1], reverse=True)
    return itens_ordenados[:quantidade]


def mostrar_relatorio(texto, contagem):
    total_de_palavras = sum(contagem.values())
    palavras_diferentes = len(contagem)
    total_de_linhas = len(texto.splitlines())

    print("\n--- Relatorio do texto ---")
    print(f"Linhas: {total_de_linhas}")
    print(f"Palavras no total: {total_de_palavras}")
    print(f"Palavras diferentes (unicas): {palavras_diferentes}")

    print("\nTop 10 palavras mais usadas:")
    for posicao, (palavra, vezes) in enumerate(palavras_mais_comuns(contagem), start=1):
        print(f"{posicao}. {palavra} - {vezes}x")
    print("---------------------------\n")


def main():
    caminho = input("Digite o caminho do arquivo .txt que voce quer analisar: ").strip()
    texto = ler_arquivo(caminho)

    if texto is None:
        print(f"Arquivo '{caminho}' nao encontrado. Verifique o caminho e tente de novo.")
        return

    if texto.strip() == "":
        print("O arquivo esta vazio, nao ha o que analisar.")
        return

    contagem = contar_palavras(texto)
    mostrar_relatorio(texto, contagem)


if __name__ == "__main__":
    main()
