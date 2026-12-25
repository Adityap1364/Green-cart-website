#!c:/python312/python.exe
import cgi
import cgitb
cgitb.enable()
print("Content-Type:text/html\n")
import mysql.connector
import os
form=cgi.FieldStorage()
#print(form)
fi=form["Photo"]
# print(fi)
#print(fi.filename)
fn=os.path.splitext(fi.filename)
# print(fn[1])
UploadFileName='abc'+fn[1]
# print(UploadFileName)
CategoryName=form.getvalue("CategoryName")
#print(CategoryName)
mydb = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",  
    database="greenkart")
# print(mydb)
mycursor = mydb.cursor()
query =f"""INSERT INTO category (Photo,CategoryName)VALUES('{UploadFileName}','{CategoryName}')"""
# print(query)
mycursor.execute(query)
mydb.commit()
Pro_id=mycursor.lastrowid
# print(Pro_id)
upload_dir=f"CategoryImage/{Pro_id}"
# print(upload_dir)
os.makedirs(upload_dir,exist_ok=True)
file_path=os.path.join(upload_dir,UploadFileName)
# print(file_path)
open(file_path,'wb').write(fi.file.read())
print(f'''
    <script>alert("Category Added Successfully!");
    location.href="CategoryList.py";
    </script>''')
