fi=form["Photo"]
#print(fi.filename)
fn=os.path.splitext(fi.filename)
#print(fn[0])
UploadFileName='pic'+fn[1]
#print(UploadFileName)
mydb = mysql.connector.connect(
host="localhost",
user="root",
password="",  
database="greenkart")
#print(mydb)
mycursor=mydb.cursor()
query=f"""SELECT * FROM adminlogin WHERE Email='{Email}'AND Password='{Password}'AND Photo='{UploadFileName}'"""
#print(query)
mycursor.execute(query)
adm_id=mycursor.lastrowid
#print(adm_id)
Upload_dir=f"AdminL/{adm_id}"
print(Upload_dir)
