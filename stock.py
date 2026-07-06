address = ["FoodMarket", "Main St", "18", "London"]
pins = {"Jack":0000, "Jill":1111, "James":2222}

print(address[0], address[1])

pin = int(input("Enter your pin: "))

def find_in_file(f):
    myfile = open("db-file.txt")
    fruits = myfile.read()
    fruits = fruits.splitlines()
    if f in fruits:
        return "That fruit is in the list."
    else:
        return "No such fruit found!"

if pin in pins.values():
    fruit = input("Enter fruit: ")
    print(find_in_file(fruit))
else:
    print("Incorrect pin!")
    print("This info can be accessed only by: ")
    for key in pins.keys():
        print(key)