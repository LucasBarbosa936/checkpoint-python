def converter_moeda(valor_real):

    taxa_dolar = 5.20
    taxa_euro = 5.60
    taxa_peso = 0.052
    taxa_iene = 0.039
    taxa_libra = 6.70

    valor_dolar = valor_real / taxa_dolar
    valor_euro = valor_real / taxa_euro
    valor_peso = valor_real / taxa_peso
    valor_iene = valor_real / taxa_iene
    valor_libra = valor_real / taxa_libra  

    print(f"Valor em Real: R${valor_real:.2f}")
    print(f"Valor em Dólar: US${valor_dolar:.2f}")
    print(f"Valor em Euro: €{valor_euro:.2f}")
    print(f"Valor em Peso Argentino: AR${valor_peso:.2f}")
    print(f"Valor em Libra Esterlina: £{valor_libra:.2f}")
    print(f"Valor em Iene: ¥{valor_iene:.2f}")



valor_real = float(input("Digite o valor em reais: R$"))
converter_moeda(valor_real)





numero = int(input("Digite um número de até 3 dígitos (0 a 999): "))


centena = (numero // 100) * 100
dezena = ((numero % 100) // 10) * 10
unidade = numero % 10


print(f"Centena = {centena}")
print(f"Dezena = {dezena}")
print(f"Unidade = {unidade}")



anos = int(input("digite sua idade em anos"))
meses = int(input("digite quantos meses adicionais"))
dias = int(input("digite os dias adicionais"))

total_dias = (anos * 365) + (meses * 30) + (dias * 1)

print(f"voce viveu aproximadamente {total_dias} dias.")



total_dias = int(input("digite o total de dias que você viveu"))

anos = (total_dias // 365)
resto = (total_dias % 365)

meses = resto // 30
dias = resto % 30

print(f"sua idade é {anos} {meses} e {dias}.")