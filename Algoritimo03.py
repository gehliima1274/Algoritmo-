# Grafo representado como dicionário
grafo = {}
grafo["inicio"] = {"a": 6, "b": 2}
grafo["a"] = {"fim": 1}
grafo["b"] = {"a": 3, "fim": 5}
grafo["fim"] = {}

infinito = float("inf")
custos = {"a": 6, "b": 2, "fim": infinito}
pais = {"a": "inicio", "b": "inicio", "fim": None}

processados = []

def ache_no_menor_custo(custos):
    menor_custo = float("inf")
    no_menor_custo = None
    for no in custos:
        custo = custos[no]
        if custo < menor_custo and no not in processados:
            menor_custo = custo
            no_menor_custo = no
    return no_menor_custo

no = ache_no_menor_custo(custos)
while no is not None:
    custo = custos[no]
    vizinhos = grafo[no]
    for n in vizinhos.keys():
        novo_custo = custo + vizinhos[n]
        if custos[n] > novo_custo:
            custos[n] = novo_custo
            pais[n] = no
    processados.append(no)
    no = ache_no_menor_custo(custos)

print("Custos mínimos:", custos)
