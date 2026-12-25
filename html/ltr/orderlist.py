#!c:/python312/python.exe
import cgi
import cgitb
cgitb.enable()
#print("Content-Type:text/html\n")
import header
import mysql.connector
mydb = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",  
    database="greenkart")
mycursor = mydb.cursor()
query=f"""SELECT * FROM ordermaster"""
#print(query) 
mycursor.execute(query)
myresult=mycursor.fetchall()  
#print(myresult)
tr_html=''
for x in myresult:
    tr_html+=f'''
    <tr>
    <td>
        <a href="orderview.py?order_id={x[1]}"><button>View</button></a>
        <a href="orderaccept.py?id={x[0]}"><button>Accept Order</button></a></td> 
                                             
        <td>{x[0]}</td>
        <td>{x[1]}</td>
        <td>{x[2]}</td>
        <td>{x[3]}</td>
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
                                                 <th>Action</th>
                                                <th scope="col">Sr.No</th>
                                                <th scope="col">userid</th>
                                                <th scope="col">order_date</th>
                                                <th scope="col">total_amount</th>
                                                <th scope="col">status</th>
                                                
                                              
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
