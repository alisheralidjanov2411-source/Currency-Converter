rates = {
    "USD": 90.5,
    "EUR": 98.2,
    "KZT": 0.2
}

amaut =float(input("Сколько у вас рублей? "))
currency = input("В какую валюту хотите перевести? (USD, EUR, KZT) ")

if currency in rates:
    result = amaut / rates[currency]
    print(f"Вы получите: {round(result, 2)}  {currency}")
else:
    print("Извините, такой валюты нет в списке.")