idade = int(input("Qual sua idade: "))


if idade >= 18:
    print("Maior de idade")

elif idade >= 16:
    print("pode votar")
else:
    print("Menor de idade")

# Operador        Descrição                                 Exemplo
   #and            e(ambas as condicionais sao verdadeiras)

   #Exemplos
   if idade > 18 and idade < 36:
       print("maior de idade e menor que 36 anos")


#Operador        Descrição
# or              ou(uma ou outra condição deve ser verdadeira

#Exemplos
if idade > 18 or idade < 4:
    print("Maior que 18 ou que 4")

    # Operador        Descrição
    # not               Negação

    #Exemplos
    if not idade == 10:
        print("Sua idade é diferente de 10")

        # Operador        Descrição
        # in                está contido

        #Exemplos

        if "a" in "palavra":
            print("Existe a letra a em palavras")

            # Operador        Descrição
                # not in            nao está contido

            #Exemplos
             if "z" not in "abc"
                 print("Nao exite a letra z em abc")
