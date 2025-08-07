nome = "Gv"    # str
idade = 26     # int
altura = 1.79  # float
is_dav = True  # boolean

idade = "30"
idade_int = int(idade) #correção de tipo

print(f"Olá, {nome}") #precisa ser str

print("Meu nome é %s e eu tenho %d anos" % (nome, idade_int))
