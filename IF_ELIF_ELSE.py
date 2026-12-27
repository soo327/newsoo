car_price = int(input("Enter the car price (in lakkhs)"))
if car_price < 15:
    print(f"carprice is {car_price}, which is affordable.")
elif 15 <= car_price < 25:
    print(f"carprice is {car_price}, which is expensive.")
elif car_price == 25:
    print(f"carprice is {car_price}, which is a budget car.")
else:
    print(f"carprice is {car_price}, which is costly.")