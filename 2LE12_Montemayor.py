try:
    file = open("message.txt", "x")
    print("File has been created successfully")
except FileExistsError:
    print("\nFile already exist. Please try again")

while True:         
    print("\nWelcome to Messaging App, Baks", "\n1. Send Message", "\n2. View Message", "\n3. Exit")
        
    userOp = input("\nEnter choice: ")
        
    def send_message():
        try:
            with open("message.txt", "a") as file:
                file.write(input("Send a message: ") + "\n")
                print("\nMessage sent!")
        except FileNotFoundError:
            print("File not found. Please try again")
            
        
    def view_message():
            with open("message.txt", "r") as file:
                content = file.read()
                print("\n-----Messages-----\n", content)
    
    if userOp == "1":
        send_message()
    elif userOp == "2":
        view_message()
    elif userOp == "3":
        print("Mana Pahawa na, Baks")
        break
    else:
        print("Operation not found. Please try again")
        continue

