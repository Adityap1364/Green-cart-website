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
                    <li>Login</li>
                </ul>
            </div>
        </section>
        <!-- page-title -->


        <!-- sign-section -->
        <section class="sign-section pb_120">
            <div class="large-container">
                <div class="sec-title centred pb_30">
                    <h2>Account <span>Login</span></h2>
                </div>
                <div class="form-inner">
                    <form method="post" action="loginbackend.py">
                        <div class="form-group">
                            <label>Email</label>
                            <input type="Email" name="Email" id="Email" required>
                        </div>
                        <div class="form-group">
                            <label>Password</label>
                            <input type="Password" name="Password" id="Password" required>
                        </div>
                        <div class="form-group message-btn">
                            <button type="submit" class="theme-btn">Log In</button>
                        </div>
                        
                    <div class="lower-text centred"><p>Not registered yet? <a href="registration.py">Create an Account</a></p></div>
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

