#!C:/Python312/python.exe
import cgi 
import cgitb 
cgitb.enable() 
print("Content-Type:text/html\n")
import mysql.connector
form=cgi.FieldStorage()
#print(form)
id=form.getvalue("id")
#print(id)
Password=form.getvalue("Password")
#print(Password)
mydb = mysql.connector.connect(
host="localhost",
user="root",
password="",  
database="greenkart")
#print(mydb)
mycursor=mydb.cursor()
query=f"""UPDATE adminlogin SET Password ='{Password}'WHERE id={id}"""
#print(query)
mycursor.execute(query)
mydb.commit()
print(f'''
<script>alert(" Password Change successfully!");
location.href="category.py";
</script>''')
