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
id=form.getvalue("id")
#print(id)
Unit=form.getvalue("Unit")
#print(Unit)
Description=form.getvalue("Description")
#print(Description)
query=f"""INSERT INTO unitmaster(Unit,Description)VALUES('{Unit}','{Description}')"""
#print(query)
mycursor.execute(query)
mydb.commit()
print(f'''
    <script>alert(" Unit  Add Successfully!");
    location.href="unitmasterList.py";
    </script>''')
