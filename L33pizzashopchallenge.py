
print("welcome to coding pizza shop!!")

pizza = input("enter a pizza of your choice(cheese, veg, chicken): ")
size = input("enter the size of your liking(small, medium, large): ")
price = 0
if pizza == "cheese":
    if size == "small":
        price = 200
    elif size == "medium":
        price = 250
    elif size == "large":
        price = 320
    else:
        print("that is not an option")
    

elif pizza == "veg":
    if size == "small":
        price = 150
    elif size == "medium":
        price = 200
    elif size == "large":
        price = 290
    else:
        print("that is not an option")


elif pizza == "chicken":
    if size == "small":
        price = 210
    elif size == "medium":
        price = 300
    elif size == "large":
        price = 390
    else:
        print("that is not an option")
else:
    print("that is not an option")

print("your total bill is ₹: ", price)











































































