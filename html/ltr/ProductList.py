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
query=f"""SELECT * FROM product"""
#print(query) 
mycursor.execute(query)
myresult=mycursor.fetchall()  
#print(myresult)
tr_html=''
for x in myresult:
    tr_html+=f'''
    <tr>
        <td>
        <a href="ProductEdit.py?id={x[0]}"><button>Edit</button></a>
        <a href="ProductDelete.py?id={x[0]}"><button>Delete</button></a></td>                                       
        <td>{x[0]}</td>
        <td><img src="ProductImage/{x[0]}/{x[1]}" style="width:100px;height:100px;"</td>
        <td><img src="ProductImage/{x[0]}/{x[2]}" style="width:100px;height:100px;"</td>
        <td><img src="ProductImage/{x[0]}/{x[3]}" style="width:100px;height:100px;"</td>
        <td>{x[4]}</td>
        <td>{x[5]}</td>
        <td>{x[6]}</td>
        <td>{x[7]}</td>
        <td>{x[8]}</td>
      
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
                        <h4 class="page-title">Product Master</h4>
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
                                <h4 class="card-title">Product Table</h4>
                               
                                <div class="table-responsive">
                                    <table class="table">
                                        <thead>
                                            <tr>
                                                 <th>Action</th>
                                                <th scope="col">Sr.No</th>
                                                <th scope="col">Image</th>
                                                <th scope="col">Image</th>
                                                <th scope="col">Image</th>
                                                <th scope="col">Product Name</th>
                                                <th scope="col">Category Name</th>
                                                <th scope="col">Product Price</th>
                                                 <th scope="col">Description</th>
                                                 <th scope="col">Deals of Day</th>
                                              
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
