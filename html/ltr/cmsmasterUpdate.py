#!c:/python312/python.exe
import cgi
import cgitb
cgitb.enable()
print("Content-Type:text/html\n")
import mysql.connector
form=cgi.FieldStorage()
#print(form)
id=form.getvalue("id")
logo=form.getvalue("logo")
slogan=form.getvalue("slogan")
address=form.getvalue("address")
phone=form.getvalue("phone")
Email=form.getvalue("Email")
Photo=form.getvalue("Photo")
info=form.getvalue("info")
mydb = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",  
    database="greenkart")
# print(mydb)
mycursor = mydb.cursor()
query=f"""UPDATE cmsmaster set logo='{logo}',slogan='{slogan}',address='{address}',phone='{phone}',Email='{Email}',Photo='{Photo}',info='{info}' WHERE id='{id}'"""
#print(query)
mycursor.execute(query)
mydb.commit()
print(f'''
    <script>alert(" CMS Master Update Successfully!");
    location.href="cmsmasterList.py";
</script>''')