import requests
resposta = requests.get('https://economia.awesomeapi.com.br/last/USD-BRL,EUR-BRL,BTC-BRL').json()

# VALOR DE COMPRA DAS MOEDAS
valor_compra_USD = resposta["USDBRL"]["bid"]
valor_compra_EUR = resposta["EURBRL"]["bid"]
valor_compra_BTC = resposta["BTCBRL"]["bid"]

valor_venda = resposta["USDBRL"]["ask"]

print("Bem-vindo à casa de câmbio!")
while True:
    moeda = input("Qual moeda deseja comprar? (USD, EUR ou BTC): ")
    if moeda == "USD" or moeda == "usd":
        print(f"Valor de compra do USD: {valor_compra_USD}")
        print(f"Valor de venda do USD: {valor_venda}")
        break
    elif moeda == "EUR" or moeda == "eur":
        print(f"Valor de compra do EUR: {valor_compra_EUR}")
        print(f"Valor de venda do EUR: {resposta['EURBRL']['ask']}")
        break
    elif moeda == "BTC" or moeda == "btc":
        print(f"Valor de compra do BTC: {valor_compra_BTC}")
        print(f"Valor de venda do BTC: {resposta['BTCBRL']['ask']}")
        break
    else:
        print("Moeda inválida. Por favor, escolha USD, EUR ou BTC.")
    
    

quantidade_compra =float(input("Qual a quantidade que deseja comprar? "))
if moeda == "USD":
    valor_total_compra = quantidade_compra * float(valor_compra_USD)
    print(f"Valor total da compra: {valor_total_compra:5.2f}; {moeda}  {valor_compra_USD} x {quantidade_compra} = {valor_total_compra:5.2f} BRL")
elif moeda == "EUR":
    valor_total_compra = quantidade_compra * float(valor_compra_EUR)
    print(f"Valor total da compra: {valor_total_compra:5.2f}; {moeda}  {valor_compra_EUR} x {quantidade_compra} = {valor_total_compra:5.2f} BRL")
elif moeda == "BTC":
    valor_total_compra = quantidade_compra * float(valor_compra_BTC)
    print(f"Valor total da compra: {valor_total_compra:5.2f}; {moeda}  {valor_compra_BTC} x {quantidade_compra} = {valor_total_compra:5.2f} BRL")