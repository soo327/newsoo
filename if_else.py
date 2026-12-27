car_price = int(input("Enter the car price (in lakkhs)"))
if car_price < 10:
    print("The car is affordable.")
    cash_in_hand = int(input("Enter the cash in hand (in lakkhs)"))
    if cash_in_hand > car_price:
        print("You can afford the car.")
    else:
        print("You cannot afford the car.")
else:
    print("The car is not affordable.")
