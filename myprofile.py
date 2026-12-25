#!C:/Python312/python.exe
import cgi 
import cgitb 
cgitb.enable() 
#print("Content-Type:text/html\n")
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
userid=form.getvalue("userid")
#print(userid)
query=f"""SELECT * FROM registration WHERE id='{userid}' """
#print(query)
mycursor.execute(query)
myresult=mycursor.fetchone()
#print(myresult)
import header
print(f"""



        <!-- page-title -->
        <section class="page-title pt_40 pb_30">
            <div class="large-container">
                <ul class="bread-crumb clearfix">
                    <li><a href="index.html">Home</a></li>
                    <li>Sign Up</li>
                </ul>
            </div>
        </section>
        <!-- page-title -->


        <!-- sign-section -->
        <section class="sign-section pb_120">
            <div class="large-container">
                <div class="sec-title centred pb_30">
                    <h2>My <span>Account</span></h2>
                </div>
                <div class="form-inner">
                    <form method="post" action="myprofilebackend.py">
                        <div class="form-group">
                            <label> id</label>
                            <input type="text" name="id" id="id" value="{myresult[0]}"readonly>
                        </div>
                        <div class="form-group">
                            <label> First Name</label>
                            <input type="text" name="FirstName" id="FirstName" value="{myresult[1]}"readonly>
                        </div>
                        <div class="form-group">
                            <label> Middle Name</label>
                            <input type="text" name="MiddleName" id="MiddleName" value="{myresult[2]}"readonly >
                        </div>
                        <div class="form-group">
                            <label> Last Name</label>
                            <input type="text" name="LastName" id="LastName" value="{myresult[3]}"readonly>
                        </div>
                        <div class="form-group">
                            <label>Email</label>
                            <input type="text" name="Email" id="Email" value="{myresult[4]}"readonly>
                        </div>
                        <div class="form-group">
                            <label>Phone</label>
                            <input type="text" name="Phone"  id="Phone" value="{myresult[5]}">
                        </div>
                        <div class="form-group">
                            <label>Address</label>
                            <input type="text" name="Address"  id="Address" value="{myresult[6]}">
                        </div>
                        <div class="form-group">
                            <label>Password</label>
                            <input type="text" name="Password"  id="Password" value="{myresult[7]}">
                        </div>
                        <div class="form-group message-btn">
                            <button type="submit" class="theme-btn">Update Account<span></span><span></span><span></span><span></span></button>
                        </div>
                        
                    </form>
                </div>
            </div>
        </section>
        <!-- sign-section end -->


        

        

        <!--Scroll to top-->
        <div class="scroll-to-top">
            <svg class="scroll-top-inner" viewBox="-1 -1 102 102">
                <path d="M50,1 a49,49 0 0,1 0,98 a49,49 0 0,1 0,-98" />
            </svg>
        </div>
        
    </div>
""")
import footer


