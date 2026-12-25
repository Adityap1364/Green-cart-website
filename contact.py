#!C:/Python312/python.exe
import cgi 
import cgitb 
cgitb.enable()
import mysql.connector
mydb = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",  
    database="greenkart")
#print(mydb)
mycursor = mydb.cursor()
query=f""" SELECT * FROM cmsmaster """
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
                    <li>Contact</li>
                </ul>
            </div>
        </section>
        <!-- page-title -->


        <!-- contact-info-section -->
        <section class="contact-info-section pb_50">
            <div class="large-container">
                <div class="sec-title centred mb_50">
                    <h2>Contact <span>Information</span></h2>
                </div>
                <div class="row clearfix">
                    <div class=" col-md-4 info-column">
                        <div class="info-block-one">
                            <div class="inner-box">
                                <div class="icon-box"><img src="assets/images/icons/icon-17.png" alt=""></div>
                                <h4>Address</h4>
                                <p>{myresult[3]}</p>
                            </div>
                        </div>
                    </div>
                    
                    <div class=" col-md-4 info-column">
                        <div class="info-block-one">
                            <div class="inner-box">
                                <div class="icon-box"><img src="assets/images/icons/icon-19.png" alt=""></div>
                                <h4>Email</h4>
                                <p>{myresult[5]}</p>
                            </div>
                        </div>
                    </div>
                    <div class=" col-md-4 info-column">
                        <div class="info-block-one">
                            <div class="inner-box">
                                <div class="icon-box"><img src="assets/images/icons/icon-20.png" alt=""></div>
                                <h4>Phone Number</h4>
                                <p>{myresult[4]}</p>
                            </div>
                        </div>
                    </div>
                </div>
            </div>
        </section>
        <!-- contact-info-section end -->


        <!-- contact-section -->
        <section class="contact-section  pb_120">
            <div class="large-container">
                <div class="inner-container">
                    <div class="row clearfix">
                        <div class="col-lg-6 col-md-12 col-sm-12 content-column">
                            <div class="form-inner">
                                <form method="post" action="contactbackend.py">
                                    <div class="row clearfix">
                                        <div class="col-lg-6 col-md-6 col-sm-12 form-group">
                                            <label> Customer Name</label>
                                            <input type="text" name="CustomerName" id="CustomerName" placeholder="Enter Your Full Name" required>
                                        </div>
                                        <div class="col-lg-6 col-md-6 col-sm-12 form-group">
                                            <label>E-mail</label>
                                            <input type="email" name="email"  id="email" placeholder="Enter Your Email" required>
                                        </div>
                                        <div class="col-lg-6 col-md-6 col-sm-12 form-group">
                                            <label>Phone</label>
                                            <input type="text" name="phone" id ="phone" placeholder="Enter Your Phone No " required>
                                        </div>
                                        <div class="col-lg-6 col-md-6 col-sm-12 form-group">
                                            <label>Subject</label>
                                            <input type="text" name="subject" id="subject" placeholder="Enter Your Message" required>
                                        </div>
                                        
                                        <div class="col-lg-12 col-md-12 col-sm-12 form-group message-btn">
                                            <button type="submit" class="theme-btn btn-one" name="submit-form">Send Message</button>
                                        </div>
                                    </div>
                                </form>
                            </div>
                        </div>
                        <div class="col-lg-6 col-md-12 col-sm-12 map-column">
                            <div class="map-inner">
                               <iframe src="https://www.google.com/maps/embed?pb=!1m18!1m12!1m3!1d3818.6458722130333!2d74.30384880836408!3d16.843915218171695!2m3!1f0!2f0!3f0!3m2!1i1024!2i768!4f13.1!3m3!1m2!1s0x3bc1060b5db6943d%3A0xd94709818112c030!2sSeema%20Biotech%20Pvt%20Ltd!5e0!3m2!1sen!2sin!4v1773919412313!5m2!1sen!2sin" width="100%" height="400px" style="border:0;" allowfullscreen="" loading="lazy" referrerpolicy="no-referrer-when-downgrade"></iframe>
  </div>
                            </div>
                        </div>
                    </div>
                </div>
            </div>
        </section>
        <!-- contact-section end -->




        
       

        <!--Scroll to top-->
        <div class="scroll-to-top">
            <svg class="scroll-top-inner" viewBox="-1 -1 102 102">
                <path d="M50,1 a49,49 0 0,1 0,98 a49,49 0 0,1 0,-98" />
            </svg>
        </div>
        
    </div>
""")
import footer

