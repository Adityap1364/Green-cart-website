#!C:/Python312/python.exe
import cgi 
import cgitb 
cgitb.enable() 
print("Content-Type:text/html\n")
import mysql.connector
mydb = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",  
    database="greenkart")
# print(mydb)
mycursor = mydb.cursor()
form=cgi.FieldStorage()
#print(form)
id=form.getvalue("id")
#print(id)
Phone=form.getvalue("Phone")
#print(Phone)
Address=form.getvalue("Address")
#print(Address)
Password=form.getvalue("Password")
#print(Password)
query=f""" UPDATE registration SET Phone='{Phone}',Address='{Address}',Password='{Password}'WHERE id='{id}'"""
#print(query)
mycursor.execute(query)
mydb.commit()
print(f'''
    <script>alert(" Account Info Update Successfully!");
    location.href="product.py";
    </script>''')