def apply_discount(price: float,percent: float)-> float:
    return price*(1-percent/100)

def flat_discount(price:float) -> float:
    return price-50
