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
id=form.getvalue("id")
#print(id)
query=f""" UPDATE review SET accept='1'"""
#print(query)
mycursor.execute(query)
mydb.commit()
print(f'''
    <script>alert("review accepted successfully!");
    location.href="reviewList.py";
    </script>''')