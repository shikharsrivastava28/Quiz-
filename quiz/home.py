from exit import Exit
from register import register_Yourself
from login import Login

def Home():
    opt = 1
    while opt != 4:
        print("🧠✨ Welcome to Brain-Buddy Quiz 🧠✨")
        print("*"*90)
        print("1. REGISTER YOURSELF 📝➕")
        print("2. LOGIN 🔐👤")
        print("3. EXIT 🚪❌")
        print("-"*90)

        opt = int(input("⌨️  Enter your choice from the menu : "))
        if opt == 1:
            register_Yourself()
        elif opt == 2:
            Login()
        elif opt == 3:
            Exit()
            return
        else:
            print("⚠️ Please Enter Valid Choice.....")
            print("-"*50)
            Home()
        
Home()