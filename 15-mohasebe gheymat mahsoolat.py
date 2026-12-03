product = [
("Laptop", 50000, 2),
("Mouse", 800, 3),
("Keyboard", 1500, 2),
("Monitor", 12000, 1)]


def calculate_cart(products):
    product_list=[]
    final_price= 0
    for name,price,number in product:
        total_price= price*number
        final_price+= total_price
        product_list.append(f'(name:{name},total price of product:{total_price})')
    return product_list , f'your final price is : {final_price}'

a= calculate_cart(product)
print(a)

