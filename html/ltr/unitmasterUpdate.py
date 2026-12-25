#!c:/python312/python.exe
import cgi
import cgitb
cgitb.enable()
print("Content-Type:text/html\n")
import mysql.connector
form=cgi.FieldStorage()
#print(form)
id=form.getvalue("id")
Unit=form.getvalue("Unit")
Description=form.getvalue("Description")
mydb = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",  
    database="greenkart")
#print(mydb)
mycursor = mydb.cursor()
query=f"""UPDATE unitmaster set Unit='{Unit}',Description='{Description}' WHERE id='{id}'"""
#print(query)
mycursor.execute(query)
mydb.commit()
print(f'''
    <script>alert(" Unit Update Successfully!");
    location.href="unitmasterList.py";
    </script>''')