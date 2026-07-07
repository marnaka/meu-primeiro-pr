def calcular_media(numeros):
    """Retorna a media aritmetica de uma lista de numeros."""
    if not numeros:
        raise ValueError("A lista nao pode ser vazia")
    return sum(numeros) / len(numeros)


if __name__ == "__main__":
    valores = [10, 20, 30, 40]
    print(f"A media eh: {calcular_media(valores)}")
