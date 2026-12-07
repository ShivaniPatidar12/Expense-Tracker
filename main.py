##EXPENSE TRACKER PROJECT 

expensesList=[]
print("Welcome to Expense Tracker:")

while True:
    print("=======TITLE======")
    print("1.Add Expense")
    print("2.View All Expenses")
    print("3.View Total Spending")
    print("4.Exit")
    
    choice=int(input("Please enter Your choice:"))
    print("Your choice is:", choice)
    
##ADD Expense
    if (choice==1):
        date=input("Which date do you spend:")
        category=input("what kind of spend did you make?(Food,travel,makeup,Books): ")
        description=input("Give me more details:")
        amount=float(input("Enter the Amount:"))
        
        expense={
            "date":date,
            "category":category,
            "description":description,
            "amount":amount
        }
        expensesList.append(expense)
        print("\n Done EXpense added successfully")
        
##VIEW ALL EXPENSES
    elif(choice==2):
        if(len(expensesList)==0):
            print("No Expenses Add expense:")
        else:
            print("===your ALL expenses==== ")
            count=1
            for item in expensesList:
                print(f"Spend {count}-> {item['date']},{item['category']} ,{item['description']},{item['amount']}")
                count+=1

##View total spend
    elif(choice==3):
        total=0
        for item in expensesList:
            total=total+item["amount"]
            
        print("\n TOTAL SPEND=",total)
        
##EXIT
    elif(choice==4):
        print("THankyou for use our system")
        break
    
    else:
        print("INVALID CHOICE,tRY AGAIN")