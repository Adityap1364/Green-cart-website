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
#print(mydb)
mycursor=mydb.cursor()
form=cgi.FieldStorage()
#print(form)
message=form.getvalue("message")
#print(message)
name=form.getvalue("name")
#print(name)
email=form.getvalue("email")
#print(email)
phone=form.getvalue("phone")
#print(phone)
address=form.getvalue("address")
#print(address)
query=f""" INSERT INTO review (message,name,email,phone,address)VALUES('{message}','{name}','{email}','{phone}','{address}')"""
#print(query)
mycursor.execute(query)
mydb.commit()
print(f'''
    <script>alert("review send successfully!");
    location.href="product.py";
    </script>''')
