#!C:/Python312/python.exe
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
mycursor=mydb.cursor()
query=f""" SELECT * FROM registration"""
#print(query)
mycursor.execute(query)
myresult=mycursor.fetchall()
#print (myresult)
tr_html=''
for x in myresult:
    tr_html+=f'''
    <tr>
                                            
                                                <td>{x[0]}</td>
                                                <td>{x[1]}</td>
                                                <td>{x[2]}</td>
                                                <td>{x[3]}</td>
                                                <td>{x[4]}</td>
                                                <td>{x[5]}</td>
                                                <td>{x[6]}</td>
                                                <td>{x[7]}</td>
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
                        <h4 class="page-title">User Master</h4>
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
                                <h4 class="card-title">User Table</h4>
                                <div class="table-responsive">
                                    <table class="table">
                                        <thead>
                                            <tr>
                                                <th >Sr.No</th>
                                                <th >First Name</th>
                                                <th >Middle Name</th>
                                                <th >Last Name</th>
                                                <th >Email</th>
                                                <th >Phone</th>
                                                <th >Address</th>
                                                <th >Password</th>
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
""")
import footer