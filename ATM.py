import time

print("Please insert your CARD")

time.sleep(5)

passward = 12345

pin = int(input("Enter your atm pin :"))

balance = 5000

if pin == passward: 
   while True:

    print("""
        1. Balance
        2. Withdraw balance
        3. Deposite balance
        4. Exit  
        """)
      
    try:
       option = int(input("Please enter your choice :"))
        
    except:
        print("Invalid choice! Try again.")  
  
       
    if option == 1:
        print(f"Your available balance is : Rs.{balance}")
        print("**************************************************")


    elif option == 2:
        withdraw_amount = int(input("Please enter withdraw_amount :"))
        balance = balance - withdraw_amount
        print(f"Rs.{withdraw_amount} is debited fron your account")
        print(f"Your Current balance is Rs.{balance}")  
        print("**************************************************")



    elif option == 3:
        deposit_amount = int(input("Please enter deposit amount :"))
        balance = balance + deposit_amount
        print(f"Rs.{deposit_amount} is credeted to your account.")
        print(f"Your Current balance is Rs.{balance}")
        print("**************************************************")



    elif option == 4:
        print("Exit!")
        print("Thanks!\n****** Visit again.!******")
        break

    else:
     print("Invalid choice!\nPlease enter a valid option.")    

else:
  print("Wrong pin!\nPlease try again.")   