#!c:/python312/python.exe
import cgi
import cgitb
cgitb.enable()
print("Content-Type:text/html\n")
import header
import mysql.connector
mydb= mysql.connector.connect(
host="localhost",
user="root",
password="",  
database="greenkart")
mycursor=mydb.cursor()
query=f""" SELECT product_id,ProductName,Photo,
SUM(quantity)AS total_sold,
COUNT(order_id)AS total_orders
FROM order_details
GROUP BY product_id,ProductName,Photo
HAVING COUNT(order_id)>1
ORDER BY total_sold DESC"""
#print(query)
mycursor.execute(query)
myresult= mycursor.fetchall()
#print(myresult)
tr_html=''
for x in myresult:
    tr_html+=f'''
    <tr>
                                          
        <td>{x[1]}</td>
        <td><img src="ProductImage/{x[0]}/{x[2]}" style="width:70px;"</td>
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
                        <h4 class="page-title">Category Master</h4>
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
                                <h4 class="card-title">Category Table</h4>
                               
                                <div class="table-responsive">
                                    <table class="table">
                                        <thead>
                                            <tr>
                                                
                                                <th scope="col">Product Name</th>
                                                <th scope="col">Image</th>
                                                <th scope="col">Total Orders</th>
                                                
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

