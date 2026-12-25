#!c:/python312/python.exe
import cgi
import cgitb
cgitb.enable()
print("Content-Type:text/html\n")
import header
form=cgi.FieldStorage()
#print(form)
order_id=form.getvalue("order_id")
#print(order_id)
import mysql.connector
mydb = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",  
    database="greenkart")
mycursor = mydb.cursor()
query=f""" SELECT * FROM order_details WHERE order_id='{order_id}'"""
#print(query)
mycursor.execute(query)
myresult=mycursor.fetchall()
print(myresult)
tr_html=''
for x in myresult:
    tr_html+=f'''
    <tr>
    
                                             
        <td>{x[3]}</td>
        <td>{x[5]}</td>
        <td>{x[6]}</td>
        <td>{x[4]}</td>
        
        
      
    </tr>
    '''
print(f"""
<div class="page-wrapper">
            <!-- ============================================================== -->
            <!-- Bread crumb and right sidebar toggle -->
            <!-- ============================================================== -->
            <div class="page-breadcrumb">
                <div class="row">
                    <div class="col-5 align-self-center">
                        <h4 class="page-title">Order Master</h4>
                        <div class="d-flex align-items-center">
                            <nav aria-label="breadcrumb">
                                
                            </nav>
                        </div>
                    </div>
                    
                </div>
            </div>
        <div class="container-fluid">
                <!-- ============================================================== -->
                <!-- Start Page Content -->
                <!-- ============================================================== -->
                <div class="row">
                    <div class="col-12">
                        <div class="card">
                            <div class="card-body">
                                <h4 class="card-title">Order Table</h4>
                               
                                <div class="table-responsive">
                                    <table class="table">
                                        <thead>
                                            <tr>
                                                 
                                                
                                                <th scope="col">Product Name</th>
                                                <th scope="col">Price</th>
                                                <th scope="col">Quantity</th>
                                                <th scope="col">Photo</th>
                                                
                                              
                                            </tr>
                                        </thead>
                                        <tbody>
                                           {tr_html} 
                                        </tbody>
                                    </table>
                                </div>
                                
                            </div>
                            </div>
                            </div>
                            </div>
                            </div>
            </div>
""")
import footer    
