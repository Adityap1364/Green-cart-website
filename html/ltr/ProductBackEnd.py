#!C:/Python312/python.exe
import cgi 
import cgitb 
cgitb.enable() 
print("Content-Type:text/html\n")
import mysql.connector
import os
form=cgi.FieldStorage()
#print(form)
Photo=form.getvalue("Photo")
#print(Photo)
ProductName=form.getvalue("ProductName")
#print(ProductName)
CategoryName=form.getvalue("CategoryName")
#print(CategoryName)
ProductPrice=form.getvalue("ProductPrice")
#print(ProductPrice)
Description=form.getvalue("Description")
#print(Description)
dealsofday=form.getvalue("dealsofday")
fi=form["Photo"]
#print(fi)
fi2=form["Photo2"]
#print(fi2.filename)
fi3=form["Photo3"]
#print(fi3.filename)
fn=os.path.splitext(fi.filename)
#print(fn[1])
fn2=os.path.splitext(fi2.filename)
#print(fn2[1])
fn3=os.path.splitext(fi3.filename)
#print(fn3[1])
uploadFileName='abc'+fn[1]
#print(uploadFileName)
uploadFileName2='xyz'+fn2[1]
#print(uploadFileName2)
uploadFileName3='pqr'+fn3[1]
#print(uploadFileName3)
mydb = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",  
    database="greenkart")
#print(mydb)
mycursor=mydb.cursor()
query=f"""INSERT INTO product(Photo,Photo2,Photo3,ProductName,CategoryName,ProductPrice,Description,dealsofday)VALUES('{uploadFileName}','{uploadFileName2}','{uploadFileName3}','{ProductName}','{CategoryName}','{ProductPrice}','{Description}','{dealsofday}')"""
#print(query)
mycursor.execute(query)
mydb.commit()
pro_id=mycursor.lastrowid
#print(pro_id)
upload_dir=f"ProductImage/{pro_id}"
#print(upload_dir)
os.makedirs(upload_dir,exist_ok=True)
file_path=os.path.join(upload_dir,uploadFileName)
#print(file_path)
file_path2=os.path.join(upload_dir,uploadFileName2)
#print(file_path2)
file_path3=os.path.join(upload_dir,uploadFileName3)
#print(file_path3)
open(file_path,'wb').write(fi.file.read())
open(file_path2,'wb').write(fi2.file.read())
open(file_path3,'wb').write(fi3.file.read())
print(f'''
    <script>alert(" Product Add Successfully!");
    location.href="ProductList.py";
    </script>''')
