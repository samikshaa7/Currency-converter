
def convert_currency(amount, from_currency, to_currency):
    rates = {
        "USD": {"INR": 83.0, "EUR": 0.91},
        "INR": {"USD": 1/83.0, "EUR": 1/91.2},
        "EUR": {"USD": 1/0.91, "INR": 91.2}
    }

    try:
        rate = rates[from_currency][to_currency]
        converted = round(amount * rate, 2)
        print(f"\n{amount} {from_currency} = {converted} {to_currency}")
    except KeyError:
        print("Conversion for these currencies is not available.")

def main():
    print("Available currencies: USD, INR, EUR")
    from_currency = input("Enter source currency: ").upper()
    to_currency = input("Enter target currency: ").upper()
    try:
        amount = float(input("Enter amount: "))
        convert_currency(amount, from_currency, to_currency)
    except ValueError:
        print("Invalid amount.")

if __name__ == "__main__":
    main()