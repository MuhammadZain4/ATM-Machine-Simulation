pin=1234
balance=1200
a=int(input("Enter a pin:"))
if a==pin:
    print("Pin is correct. Welcome To the ATM")
    while True:
        print("            MENU          ")
        print("1: Press 1 for Checking Balance")
        print("2: Press 2 for Deposit Money")
        print("3: Press 3 for Withdraw Money:")
        print("4: Press 4 for Exit")
        choice=int(input('Enter your choice:'))
        if choice ==1:
            print(f"Your Current Balance is :{balance}")
        elif choice==2:
            amount=int(input("Enter amount you want to deposit:"))
            balance+=amount
            print(f"After deposit , Current Balance is: {balance}")
        elif choice==3:
            amount=int(input("Enter amount you want to withdraw:"))
            if amount>balance:
                print("Insufficient balance")
            else:
                balance-=amount
                print(f"After withdraw, Cureent balance is: {balance}")
        elif choice==4:
            print("Thank you for using ATM")
            break
        else:
            print("Invalid , Please select between 1/4")
else:
    print("Please enter correct pin")