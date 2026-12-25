#!c:/python312/python.exe
import cgi
import cgitb
cgitb.enable()
print("Content-Type:text/html\n")
import mysql.connector
import os
import glob
form=cgi.FieldStorage()
#print(form)
id=form.getvalue("id")
CategoryName=form.getvalue("CategoryName")
mydb = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",  
    database="greenkart")
# print(mydb)
mycursor = mydb.cursor()
if "Photo" in form:
    fi=form['Photo']
    #print(fi.filename)
    if fi.filename:
        Upload_dir=f"CategoryImage/{id}"
        #print(Upload_dir)
        os.makedirs(Upload_dir,exist_ok=True)
        old_files=glob.glob(os.path.join(Upload_dir,"abc.*"))
        for file in old_files:
            os.remove(file)
        ext=os.path.splitext(fi.filename)[1]
        UploadFileName="abc"+ext
        file_path=os.path.join(Upload_dir,UploadFileName)
        with open(file_path,'wb')as f:
            f.write(fi.file.read())
        query=f"""UPDATE category set CategoryName='{CategoryName}',Photo='{UploadFileName}' WHERE id='{id}'"""
        #print(query)
        mycursor.execute(query)
    else:
        query=f""" UPDATE category set CategoryName='{CategoryName}'WHERE id='{id}'""" 
        mycursor.execute(query)
else:
    query=f""" UPDATE category set CategoryName='{CategoryName}'WHERE id='{id}'""" 
    mycursor.execute(query)
mydb.commit()
print(f'''
    <script>alert(" Category Update Successfully!");
    location.href="CategoryList.py";
    </script>''')

