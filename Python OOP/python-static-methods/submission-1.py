class CurrencyConverter:
    rates = {  
        'EUR': 1.20,  # 1 EUR = 1.20 USD
        'JPY': 0.01   # 1 JPY = 0.01 USD
    } # Class attribute
    # TODO: Implement the static method `to_usd`
    @staticmethod
    def to_usd(amount: int, currency_code: str):
        new_amount = 0
        rates = CurrencyConverter.rates
        for key, value in rates.items():
            if (value != 0) and (key == currency_code):
                new_amount = amount * value    
                return new_amount   
        return new_amount

print(f"100 EUR = {CurrencyConverter.to_usd(100, 'EUR')} USD")     # 120 USD
print(f"100 JPY = {CurrencyConverter.to_usd(100, 'JPY')} USD")     # 1 USD
