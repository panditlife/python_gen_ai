def calculate_total(prices : list)-> float:
    return sum(prices)

def apply_tax(amount:float)->float:
    return amount*(1+5/100)
