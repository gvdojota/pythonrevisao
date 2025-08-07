contador = 0

while contador < 11:
    print(f"Contador:{contador}")
    contador += 1

tabuada = int(input("Digite um numero: "))

for i in range(1, 11):
    resultado = tabuada * i
    print(f"{tabuada} x {i} = {resultado} ")