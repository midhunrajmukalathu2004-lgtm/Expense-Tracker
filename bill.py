import mysql.connector
connection = mysql.connector.connect(
    host = "localhost",
    user = "root",
    password = "root",
    database = "store"
)
cursor = connection.cursor()


name = input("Customer name :")
cus_id = int(input("Customer ID :"))
query = "select * from customer_details where CUS_ID =%s and NAME =%s"
cursor.execute(query,(cus_id,name))
result = cursor.fetchone()
if result:
    num = int(input("Enter the Product ID :"))
    query = "select * from product_details where ID = %s"
    cursor.execute(query,(num,))
    product = cursor.fetchone()
    if product:
        print("Prodcuct Details :",product)
    else:
        print("Product Not Found")
    unit = int(input("Enter the number of products :"))
    amount =  product[2]*unit
    print("Amount :",amount)  
    file = open("bill.txt","w")
    file.write("=======SHOPPING BILL=======\n")
    file.write("Customer Name :"+ name +"\n" )
    file.write("Customer ID   :"+ str(cus_id) +"\n" )
    file.write("------------------------------\n" )
    print()
    file.write("Product Name  :"+ str(product[1]) +"\n" )
    file.write("Product ID    :"+ str(product[0]) +"\n" )  
    file.write("Price         :"+ str(product[2]) +"\n" )
    file.write("Quantity      :"+ str(unit) +"\n" )
    file.write("Total amount  : Rs"+ str(amount) +"\n" )
    file.write("=================================" )

else:
    print("INVALID CUSTOMER")    

connection.close()






    
