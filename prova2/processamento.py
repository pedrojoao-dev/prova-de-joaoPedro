def validar_grupo(texto):
    """Recebe texto. Devolve (tamanho, None) ou (None, mensagem)."""
    grupo = texto.strip()

    if grupo == "":
        return None, ('campo obrigatório')
    try:
        grupoin = int(grupo)
    except ValueError:
        return None, ("não é um numero inteiro")
    if grupoin <1  or grupoin >8:
        return None, ("fora do escopo esperado")
    return grupoin, None


def filtrar_oficinas(oficinas, tamanho):
    """Recebe uma lista e um inteiro válido. Devolve uma lista de oficinas."""
    lista_filtrada = []
    for i in oficinas:
        if i['aberta']:
            if i["vagas"] >= tamanho:
                lista_filtrada.append(i)
    return lista_filtrada





# 4. Explique uma decisão. Complete os comentários abaixo.
# Trecho que decide a inclusão:
#
# Robótica e Cinema para um grupo de 4 pessoas:
#
# Se precisasse sobrar uma vaga após acomodar o grupo (regra e resultado):

# cinema não aparece por que ela está fechada  {"nome": "Cinema", "aberta": False, "vagas": 8}
# eu pegaria o tamanho e diminuaria com a quantidades de vagas, se caso ficasse igual a zero logo sei que ficará sem vagas, se ficar diferente sei que vai sobrar
