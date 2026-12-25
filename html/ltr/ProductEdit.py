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
query=f"""SELECT * FROM product WHERE id={id}"""
#print(query)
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
                        <h4 class="page-title">Product Master</h4>
                        <div class="d-flex align-items-center">
                            <nav aria-label="breadcrumb">
                                
                            </nav>
                        </div>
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
                                <h4 class="card-title">Product Form</h4>
                                
                               <form class="m-t-30" action="ProductUpdate.py" method="POST" enctype="multipart/form-data">
                                    <div class="form-group">
                                     <div class="form-group">
                                        <label for="exampleInputEmail1">Sr.No</label>
                                        <input type="text" class="form-control" id="id" readonly name="id" aria-describedby="emailHelp" placeholder="SrNo" value={myresult[0]}>
                                    </div>
                                    <div class="form-group">
                                        <label for="exampleInputPassword1">Image</label>
                                        <input type="File" class="form-control" id="Photo" name="Photo" placeholder="Upload Your Photo">
                                    </div>
                                    <div class="form-group">
                                        <label for="exampleInputPassword1">Image2</label>
                                        <input type="File" class="form-control" id="Photo2" name="Photo2" placeholder="Upload Your Photo">
                                    </div>
                                    <div class="form-group">
                                        <label for="exampleInputPassword1">Image3</label>
                                        <input type="File" class="form-control" id="Photo3" name="Photo3" placeholder="Upload Your Photo">
                                    </div>
                                   
                                    
                                   
                                    <div class="form-group">
                                        <label for="exampleInputPassword1">Product Name</label>
                                        <input type="text" class="form-control" id="ProductName" name="ProductName" placeholder="Product Name" value={myresult[2]}>
                                    </div>
                                    <div class="form-group">
                                        <label for="exampleInputPassword1">Category Name</label>
                                        <input type="text" class="form-control" id="CategoryName" name="CategoryName" placeholder="Category Name" value={myresult[3]}>
                                    </div>
                                     <div class="form-group">
                                        <label for="exampleInputPassword1">Product Price</label>
                                        <input type="text" class="form-control" id="ProductPrice" name="ProductPrice" placeholder="Product Price" value={myresult[4]}>
                                    </div>
                                    <div class="form-group">
                                        <label for="exampleInputPassword1">Description</label>
                                        <input type="text" class="form-control" id="Description" name="Description" placeholder="Description" value={myresult[5]}>
                                    </div>
                                    <div class="form-group">
                                        <label for="exampleInputPassword1">Select deals of day</label>
                                        <select name="dealsofday" id="dealsofday" class="form-control">
                                            <option>Select</option>
                                            <option value="1">Yes</option>
                                             <option value="0">No</option>
                                        </select>
                                    </div>
                                    <button type="submit" class="btn btn-primary">Submit</button>
                                </form>
                            </div>
                        </div>
                    </div>
                </div>
                <!-- row -->
                </div><!-- Row -->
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
            <!-- footer -->
            <!-- ============================================================== -->
""")
import footer