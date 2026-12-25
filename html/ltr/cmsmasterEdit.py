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
# print(mydb)
mycursor = mydb.cursor()
form=cgi.FieldStorage()
#print(form)
id=form.getvalue("id")
#print(id)
query=f"""SELECT * FROM cmsmaster WHERE id={id}"""
print(query)
mycursor.execute(query)
myresult=mycursor.fetchone()
#print(myresult)
print(f"""
<!-- ============================================================== -->
        <!-- End Left Sidebar - style you can find in sidebar.scss  -->
        <!-- ============================================================== -->
        <!-- ============================================================== -->
        <!-- Page wrapper  -->
        <!-- ============================================================== -->
        <div class="page-wrapper">
            <!-- ============================================================== -->
            <!-- Bread crumb and right sidebar toggle -->
            <!-- ============================================================== -->
            <div class="page-breadcrumb">
                <div class="row">
                    <div class="col-5 align-self-center">
                        <h4 class="page-title">CMS Master</h4>
                        <div class="d-flex align-items-center">
                            <nav aria-label="breadcrumb">
                                 
                            </nav>
                        </div>
                    </div>
                    <div class="col-7 align-self-center">
                        <div class="d-flex no-block justify-content-end align-items-center">
                           
                    </div>
                </div>
            </div>
            <!-- ============================================================== -->
            <!-- End Bread crumb and right sidebar toggle -->
            <!-- ============================================================== -->
            <!-- ============================================================== -->
            <!-- Container fluid  -->
            <!-- ============================================================== -->
            <div class="container-fluid">
                <!-- ============================================================== -->
                <!-- Start Page Content -->
                <!-- ============================================================== -->
                <!-- row -->
                <div class="row">
                    <div class="col-12">
                        <div class="card">
                            <div class="card-body">
                                <h4 class="card-title">CMS Master Form</h4>
                                
                                <form class="m-t-30" Action="cmsmasterUpdate.py"  method="POST" enctype="multipart/form-data">
                                    <div class="form-group">
                                        <label for="exampleInputEmail1">Sr No</label>
                                        <input type="text" class="form-control" id="id" name="id" readonly aria-describedby="emailHelp" placeholder="Enter Sr No" value="{myresult[0]}" >
                                        
                                    </div>
                                     
                                        <div class="form-group">
                                        <label for="exampleInputEmail1">Logo</label>
                                        <input type="text" class="form-control" id="logo" name="logo" aria-describedby="emailHelp" placeholder="Enter Your Logo" value="{myresult[1]}">
                                        
                                    </div>
                                    <div class="form-group">
                                        <label for="exampleInputPassword1">Slogan</label>
                                        <input type="text" class="form-control" id="slogan" name="slogan" placeholder="Enter Slogan" value="{myresult[2]}">
                                    </div>
                                        <div class="form-group">
                                        <label for="exampleInputEmail1">Address</label>
                                        <input type="text" class="form-control" id="address" name="address" aria-describedby="emailHelp" placeholder="Enter Address" value="{myresult[3]}">
                                        
                                    </div>
                                    <div class="form-group">
                                        <label for="exampleInputEmail1">Phone</label>
                                        <input type="text" class="form-control" id="phone" name="phone" aria-describedby="emailHelp" placeholder="Enter Phone" value="{myresult[4]}">
                                        
                                    </div>
                                    <div class="form-group">
                                        <label for="exampleInputEmail1">Email</label>
                                        <input type="text" class="form-control" id="email" name="email" aria-describedby="emailHelp" placeholder="Enter email" value="{myresult[5]}">
                                        
                                    </div>
                                    <div class="form-group">
                                        <label for="exampleInputEmail1">Photo</label>
                                        <input type="text" class="form-control" id="photo" name="photo" aria-describedby="emailHelp" placeholder="Enter Photo" value="{myresult[6]}">
                                        
                                    </div>
                                    <div class="form-group">
                                        <label for="exampleInputEmail1">Info</label>
                                        <input type="text" class="form-control" id="info" name="info" aria-describedby="emailHelp" placeholder="Enter info" value="{myresult[7]}">
                                        
                                    </div>
                                     
                                     
                                     
                                    <button type="submit" class="btn btn-primary">Submit</button>
                                </form>
                            </div>
                        </div>
                    </div>
                </div>
                 
                <!-- ============================================================== -->
                <!-- End PAge Content -->
                <!-- ============================================================== -->
                <!-- ============================================================== -->
                <!-- Right sidebar -->
                <!-- ============================================================== -->
                <!-- .right-sidebar -->
                <!-- ============================================================== -->
                <!-- End Right sidebar -->
                <!-- ============================================================== -->
            </div>
            <!-- ============================================================== -->
            <!-- End Container fluid  -->
            <!-- ============================================================== -->
            <!-- ============================================================== -->
        
""")
import footer