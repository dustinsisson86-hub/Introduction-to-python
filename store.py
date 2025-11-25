from catalog import catalog

# global shopping cart
cart = []

def print_header(text):
    print('----')
    print(text)
    print('----')

def print_menu():
    print('Menu')
    print('1. - View Catalog')
    print('2. - Search Product')
    print('3. - View Cart')
    # Add more
    print('Q. - Quit')

def print_catalog():
    print_header('-Our Catalog-')

    if not catalog:
        print('Catalog is empty. Double-check your catalog import/data.')
        return

    for prod in catalog:
        print(f'| {prod["id"]} | {prod["title"].ljust(15)} | ${prod["price"]} |')

    answer = input('Type id to add (N to close): ').strip()
    if answer.lower() == 'n':
        return
    else:
        add_product_to_cart(answer)

def add_product_to_cart(prod_id):
    found = False
    for prod in catalog:
        if str(prod["id"]) == str(prod_id).strip():
            found = True
            cart.append(prod)
            print(f'{prod["title"]} added to your cart')
            print(f'Debug: Cart now has {len(cart)} items')
            break

    if not found:
        print('This item isn’t available (ID mismatch).')
        print('--------------\n')

def search_product():
    found = False
    print_header('-Search Product:-')
    prod_title = input('search text: ').strip()
    for prod in catalog:
        if prod_title.lower() in prod["title"].lower():
            found = True
            print(f'| {prod["id"]} | {prod["title"].ljust(15)} | ${prod["price"]:.2f} |')
            choice = input('Add to cart? (Y/N): ').strip().lower()
            if choice == 'y':
                add_product_to_cart(prod["id"])
                break
    
    if not found:
        print('Error: Item isn’t available')

def view_cart():
    print(f'Debug: cart length is {len(cart)}')
    if not cart:
        print('Your cart is empty.')
        return

    print_header('-Your Shopping Cart-')
    total = 0
    for prod in cart:
        print(f'{prod["title"].ljust(15)} | ${prod["price"]:.2f}')
        total += prod['price']
    
    print(f'\nTotal: ${total:.2f}')
    print('--------------\n')

# main program loop
option = ''

while option.lower().strip() != 'q':
    print_header('Welcome to store xy')
    print_menu()

    option = input('Choose an option: ').strip()

    if option == '1':
        print_catalog()
    elif option == '2':
        search_product()
    elif option == '3':
        view_cart()
    elif option.lower() == 'q':
        print('Goodbye')
        break
    else:
        print('** Error **')
        print('---------\n')