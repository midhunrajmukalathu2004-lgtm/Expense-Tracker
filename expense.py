
import mysql.connector
connection = mysql.connector.connect(
    host = "localhost",
    user = "root",
    password = "root",
    database = "expense"
)
cursor = connection.cursor()
# cursor.execute('''CREATE TABLE categories(ID INT PRIMARY KEY,CAT VARCHAR(90))''')
# cursor.execute('''insert into categories values(1,"FOOD")''')
# cursor.execute('''insert into categories values(2,"TRAVEL")''')
# cursor.execute('''insert into categories values(3,"SHOPPING")''')
# cursor.execute('''insert into categories values(4,"BILLS")''')
# cursor.execute('''create table expense_details(ID int primary key, Amount int, Category int, Date date,Payment varchar(90),foreign key (category) references categories(ID))''')
# cursor.execute('''create table income(Month varchar(90),Income int,Balance int)''')
# cursor.execute('''insert into income values("JAN",25000 ,0)''')

# JAN EXPENSES
# cursor.execute('''insert into expense_details values(101,700,1,"2026-01-02","GPAY")''')
# cursor.execute('''insert into expense_details values(102,7000,4,"2026-01-03","GPAY")''')
# cursor.execute('''insert into expense_details values(103,1000,3,"2026-01-20","CASH")''')
# cursor.execute('''insert into expense_details values(104,700,2,"2026-01-02","GPAY")''')
# cursor.execute('''select sum(Amount)from expense_details''')
# total = cursor.fetchone()[0]
# print("Total :",total)
# cursor.execute('''select * from categories''')
# for i in cursor.fetchall():
#     print(i)
print()
print()
print("-----EXPENSE CATEGORIES-----")
print()
cursor.execute('''select * from categories''')
for i in cursor.fetchall():
    print(i)
print()
print() 
print("-------EXPENSE DETAILS--------")   
cursor.execute('''select * from expense_details''')
for j in cursor.fetchall():
    print(j)  
print()
print()
while True:
    print("=======EXPENSE TRACKER======\n")
    print("1. Add New Expense")
    print("2. Add a new category")
    print("3. View All Expenses")
    print("4. View Total Spending for a month")
    print("5. View Spending by category")
    print("6. Exit")
    choice = int(input("Select your choice :"))
    def new_expense():
        id = int(input("Enter ID :"))
        if id<100:
            print("ID must be greater than 100")
            return
        amount = int(input("Enter amount :"))
        category = int(input("Enter category ID :"))
        date = input("Enter the date (YYYY-MM-DD)")
        payment = input("Enter the payment method :")
        query = "insert into expense_details values(%s,%s,%s,%s,%s)"
        values = (id,amount,category,date,payment)
        cursor.execute(query,values)
        connection.commit()
        print("---New Expense Added--- ")

    def new_category():
        new_id = int(input("Enter the ID :"))
        new_cat = input("Enter the Category :")
        result = "insert into  categories value(%s,%s)"
        cat = (new_id,new_cat)
        cursor.execute(result,cat)
        connection.commit()
        print("---New Category Added---")

    def view_expense():
        month = input("Enter the month to view expense (YYYY-MM) :")
        view = "select * from expense_details where date like  %s"
        cursor.execute(view,(month+"%",))
        for i in cursor.fetchall():
            print("---Expense of month",month, "is :",i,"---")
        

    def total():
        spend_month = input("Enter the Date (YYYY-MM) :")
        query_3 = "select sum(Amount)from expense_details where date like  %s"
        cursor.execute(query_3,(spend_month +"%",))
        total = cursor.fetchone()[0]
        print("Total Spending :",total) 
        
    def cat_spend():
        num = int(input("Enter the Category ID :"))
        month_2 = input("Enter the date (YYYY-MM) :")
        query_4 = "select * from expense_details where  category = %s and date like %s"
        cursor.execute(query_4,(num,month_2+"%",))
        for i in cursor.fetchall():
            print("Spending by category is :",i)


    def exit():
        print("Exit")
       

    if choice == 1:
        new_expense()
    elif choice == 2:
        new_category()
    elif choice ==3:
        view_expense()
    elif choice ==4:
        total()
    elif choice ==5:
        cat_spend()
    elif choice ==6:
        exit()
        print("=======Thankyou for using EXPENSE TRACKER=======")
        break
    else:
        print("---Invalid Choice---")                        
connection.close()

    
    


