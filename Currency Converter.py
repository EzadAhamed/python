import requests

url = "https://open.er-api.com/v6/latest/USD"

response = requests.get(url).json()

amount = float(input("Enter amount: "))
'''
Sample codes: USD, EUR, GBP, JPY, INR, AUD, CAD, CHF, CNY, HKD, SGD
'''
currency = input("From currency (e.g. INR): ").upper()
to_currency = input("To currency (e.g. EUR): ").upper()

rates = response["rates"]

if currency in rates and to_currency in rates:
    usd_amount = amount / rates[currency]
    converted = usd_amount * rates[to_currency]
    print(f"{amount} {currency} = {converted:.2f} {to_currency}")
else:
    print("Invalid currency code")