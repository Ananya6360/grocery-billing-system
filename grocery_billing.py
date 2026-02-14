import sqlite3

conn=sqlite3.connect("grocery.db")
cursor=conn.cursor()
cursor.execute("CREATE TABLE IF NOT EXISTS grocery (item TEXT PRIMARY KEY, price INTEGER, quantity INTEGER)")
cursor.execute("CREATE TABLE IF NOT EXISTS customer(name TEXT PRIMARY KEY, phone_number INTEGER, date TEXT)")
print("____________________________________________________________________________________________")
print("                           SUPER MARKET SHIVAMOGGA                                          ")
print("____________________________________________________________________________________________")

name=input("Enter customer name: ")
phone=input("Enter phone number: ")
date=input("Enter date: ")
cursor.execute("INSERT OR IGNORE INTO customer VALUES (?,?,?)",(name,phone,date))
item_data=[]
while True:
    item = input("Enter item name: ")
    price = int(input("Enter item price: "))
    quantity = int(input("Enter quantity: "))
    item_data.append((item,price,quantity))
    more=input("Do you have more item? (y/n): ").lower()
    if more!="y":
        break;
for items_data in item_data:
    cursor.execute("INSERT OR IGNORE INTO grocery VALUES(?,?,?)",items_data)
conn.commit()
cursor.execute("SELECT * FROM grocery")
rows=cursor.fetchall()
total=0
final_bill=0
for item,price,quantity in rows:
    print(f"{item}={price}*{quantity}")
    total+=price*quantity
    final_bill+=price*quantity
print(".............................................................................................")
print(f"your Total bill is : {total}")
if final_bill>=1000:
    discount=final_bill*0.1
    final=final_bill-discount
    print("discount:",discount)
    print("final amount:",final)
print("______________________________________________________________________________________________")
print("                            THANK YOU FOR VISITING                                            ")
print("______________________________________________________________________________________________")
conn.close()


