def make_pizza (*topping, size, flavour):
    """apresenta a pizza que estamos prestes a preparar"""
    for i in topping:
        print(f'We are adding our {i}')
    
    print(f'Your {flavour} pizza, {size}, and the toppings: {topping}')
    return topping

