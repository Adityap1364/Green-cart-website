#!c:/python312/python.exe
import cgi
import cgitb
cgitb.enable()
print("Content-Type:text/html\n")
import mysql.connector
form=cgi.FieldStorage()
#print(form)
id=form.getvalue("id")
ProductName=form.getvalue("ProductName")
ProductPrice=form.getvalue("ProductPrice")
Description=form.getvalue("Description")
dealsofday=form.getvalue("dealsofday")
mydb = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",  
    database="greenkart")
# print(mydb)
mycursor = mydb.cursor()
query=f"""UPDATE product set ProductName='{ProductName}',ProductPrice='{ProductPrice}',Description='{Description}',dealsofday='{dealsofday}' WHERE id='{id}'"""
#print(query)
mycursor.execute(query)
mydb.commit()
print(f'''
    <script>alert(" Product Update Successfully!");
    location.href="ProductList.py";
    </script>''')
