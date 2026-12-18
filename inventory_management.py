
products = []

while True:
    print('1. Add Products')
    print('2. Inventory Report')
    print('3. Low Stock Products')
    print('4. Search Product')
    print('5. Exit')

    choice = input('Enter your choice: ')

    if choice == '1':

        while True:
            name = input('Enter product name: ')

            if name == 'stop':
                break

            found = 0

            for i in products:
                if i[0] == name:
                    found += 1

            if found > 0:
                print('Product already exists!')
                continue

            while True:
                price = float(input('Enter product price: '))

                if price > 0:
                    break
                else:
                    print('Invalid price!')

            while True:
                stock = int(input('Enter product stock: '))

                if stock >= 0:
                    break
                else:
                    print('Invalid stock!')

            product = [name, price, stock]
            products.append(product)

    elif choice == '2':

        print('Inventory Report')

        if len(products) == 0:
            print('No products registered!')

        else:
            quantity = 0

            for i in products:
                quantity += i[2]

            print(f'All Quantity = {quantity}')

            all_price = 0

            for i in products:
                a = i[1] * i[2]
                all_price += a

            print(f'Total Inventory Value: {all_price}')

            most_expensive = products[0]
            cheapest = products[0]

            for i in products:

                if i[1] > most_expensive[1]:
                    most_expensive = i

                if i[1] < cheapest[1]:
                    cheapest = i

            print(f'Most Expensive: {most_expensive}')
            print(f'Cheapest: {cheapest}')

    elif choice == '3':

        print('Low Stock Products')

        low_stock_products = 0

        for i in products:

            if i[2] <= 3:
                print(f'{i[0]} - {i[2]} units')
                low_stock_products += 1

        if low_stock_products == 0:
            print('No low stock products')

    elif choice == '4':

        print('Search Product')

        while True:
            name = input('Enter product name: ')

            if name == 'stop':
                break

            found = 0

            for i in products:
                if name == i[0]:
                    print(i)
                    found += 1

            if found == 0:
                print('Product not found!')

    elif choice == '5':
        break

    else:
        print('Invalid choice!')
