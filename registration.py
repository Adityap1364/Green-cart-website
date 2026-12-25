#!C:/Python312/python.exe
import cgi 
import cgitb 
cgitb.enable() 
import header
print("""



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
                    <h2>Create <span>Account</span></h2>
                </div>
                <div class="form-inner" >
                    <form method="post" action="registrationbackend.py" enctype="multipart/form-data">
                        <div class="form-group">
                            <label> First Name</label>
                            <input type="text" name="FirstName" id="FirstName" required>
                        </div>
                        <div class="form-group">
                            <label> Middle Name</label>
                            <input type="text" name="MiddleName"id="MiddleName" required>
                        </div>
                        <div class="form-group">
                            <label> Last Name</label>
                            <input type="text" name="LastName" id="LastName" required>
                        </div>
                        <div class="form-group">
                            <label>Email</label>
                            <input type="email" name="Email" id="Email" required>
                        </div>
                        <div class="form-group">
                            <label>Phone</label>
                            <input type="text" name="Phone"  id="Phone" required>
                        </div>
                        <div class="form-group">
                            <label>Address</label>
                            <input type="text" name="Address" id="Address"  required>
                        </div>
                        <div class="form-group">
                            <label>Password</label>
                            <input type="password" name="Password" id="Password" required>
                        </div>
                        <div class="form-group">
                            <label>Your Photo</label>
                            <input type="file" name="Photo" id="Photo" required>
                        </div>
                        <div class="form-group message-btn">
                            <button type="submit" class="theme-btn">Sign Up<span></span><span></span><span></span><span></span></button>
                        </div>
                        
                    </form>
                    <div class="lower-text centred"><p>Already have an account? <a href="login.py">Login Here</a></p></div>
                    </div>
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

