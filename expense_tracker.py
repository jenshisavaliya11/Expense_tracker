
#Expense Tracker Project
expenses=[] #list of all expenses
print("welcome to Expense Tracker :")

while True:
    print("===Menu===")
    print("1.Add Expense")
    print("2.View All Expenses")
    print("3.View Total Kharcha")
    print("4.Exit")

    choice=int(input("Please Enter Your Choice:"))
    #add expense
    if(choice==1):
        date=input("Enter the Date:")
        category=input("Enter the Category(EX.food,travel,shopping):")
        description=input("Enter Description:")
        amount=float(input("Enter the Amount:"))
        expense={
            "date":date,
            "category":category,
            "description":description,
            "amount":amount
        }

        expenses.append(expense)
        print("Done bro.Expense is added successfully")

    #view all expenses
    if(choice==2):
        if(len(expense)==0):
            print("No Expenses Added.")
        else:
            print("=== It's Your All Expenses ===")
            count=1
            for eachkharcha in expenses:
                print(f"Kharcha Number {count} -> {eachkharcha["date"]},{eachkharcha["category"]},{eachkharcha["description"]},{eachkharcha["amount"]} ")
                count=count+1

    if(choice==3):
        total=0
        for eachkharcha in expenses:
            total=total+eachkharcha["amount"]
        print("\n Total Kharcha=",total)
    if(choice==4):
        print("Thank you for the use of our system!")
        break

   
