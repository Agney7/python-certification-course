itmes = [
    {"name":"apple", "price":"23" ,"Quantity":"1"}
]

def addItem():
    name = input("enter the name of product")
    price=input("enter the price of the product")
    quantity=input("enter the quantity of the product")

    newItem = {
        "name": name,
        "price": price,
        "Quantity": quantity
    }
    itmes.append(newItem)

def displayItem():
    for data in itmes:
        name = data["name"]
        price = data["price"]
        quantity = data["Quantity"]
    print("Displaying items")
    print(f" Name - {name} \n price - {price} \n quantity - {quantity} ")
def main():
    while(True):
         print("WELCOME TO BHAGAVAN MART")
         print( "\n Enter 1 for Adding  Product  \n Enter 2 for Display \n Enter 3 for exit \n")
         choice = input("Enter Your choice:")
         if (choice == '1'):
            addItem()
         elif( choice =='2'):
             displayItem()
         elif(choice == '3'):
             break
main()

    