# lista em pythom
#
nomes = ["Gv", "Amanda", "Julio"]
print(nomes[0])
nomes.append("Neymar")  # Adiciona algo a lista
print(nomes)

nomes.append("Cristiano Ronaldo")
nomes.insert(1, "Bebê Reborn")  # insere um elemento na posição inserida
nomes.remove("Gv")  # Remove um elemento
nomes.pop()  # Remove o ultimo valor
nomes.sort()  # Ordena os itens na lista
nomes.reverse()  # Inverte a ordem dos itens a lista

print(nomes)

# Tuplas imutaveis, ordenadas, e tambem aceitam elemento repetidos

dias = ("Segunda", "Terça", "Quarta")
list = list(dias)
list.append("Quinta")
tupla = tuple(list)

# dict
# Armazena páres de chave-valor sao mútaveis e nao tem ordem garantida

aluno = {
    "nome": "Gv",
    "idade": 26,
    "curso": "Python"
}
print(aluno["Gv"])
aluno["idade"] = 26
aluno["nota"] = 9.7

aluno.keys()  # Reforma todas as chaves de dict aluno
aluno.values()  # retorna todos os valores de dict aluno
aluno.items()  # retorna tuplas(chaves e valores)
aluno.get("curso")  # Acessa com segurancça uma chave dentro do dict
