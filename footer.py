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
print(f"""
 <!-- main-footer -->
        <footer class="main-footer home-3 footer-light">
            
            <div class="widget-section p_relative pt_100 pb_80">
                <div class="container">
                    <div class="row">
                        <div class="col-md-4">
                            <div class="tp-footer-widget logo-widget">
                                <figure class="footer-logo"><a href="index.html"><img src="assets/images/GK.png"alt=""></a></figure>
                                <p style="font-size: 15px;color: #FFFFFF;"><i><b>GreenKart is dedicated to providing fresh and high-quality vegetables directly from the farm to your home. Our commitment to freshness and quality ensures that every meal is wholesome and delicious. Choose GreenKart for a healthier and happier lifestyle.</i></b></p>
                            </div>
                        </div>
                        <div class=" col-md-2">
                            <div class="tp-footer-widget links-widget">
                                <div class="widget-title">
                                    <h4>Pages</h4>
                                </div>
                                <div class="widget-content">
                                    <ul class="links-list clearfix">
                                        <li><a href="about.py">Home</a></li>
                                        <li><a href="about.py">About</a></li>
                                        <li><a href="contact.py">Contact</a></li>
                                        <li><a href="product.py">Product</a></li>
                                        <li><a href="category.py">Category</a></li>
                                        <li><a href="login.py">Login</a></li>
                                        <li><a href="registration.py">Registration</a></li>
                                        <li><a href="myprofile.py">My Profile</a></li>
                                    </ul>
                                </div>
                            </div>
                        </div>
                        <div class=" col-md-3">
                            <div class="tp-footer-widget links-widget">
                                <div class="widget-title">
                                    <h4>Category</h4>
                                </div>
                                <div class="widget-content">
                                    <ul class="links-list clearfix">
                                        <li><a href="index.html">Leafy Vegetables</a></li>
                                        <li><a href="contact.html">Root Vegetables</a></li>
                                        <li><a href="index.html">Stem Vegetables</a></li>
                                        <li><a href="index.html">Bulb Vegetables</a></li>
                                        <li><a href="index.html">Flower Vegetables</a></li>
                                        <li><a href="index.html">Fruit Vegetables</a></li>
                                        <li><a href="index.html">Seed Vegetables</a></li>
                                        <li><a href="index.html">Tuber Vegetables</a></li>
                                    </ul>
                                </div>
                            </div>
                        </div>
                        
                        <div class="col-md-3">
                            <div class="tp-footer-widget subscribe-widget">
                                <div class="widget-title">
                                    <h4 style="margin-left=5%;">Address</h4>
                                </div>
                                <div class="widget-content">
                                    <ul class="info-list clearfix">
                                        <li>
                                        <i class="fa fa-map-marker" aria-hidden="true"></i>

                                        {myresult[3]}
                                        </li>
                                        <li>
                                        <i class="fa fa-envelope" aria-hidden="true"><a href="mailto:info@example.com"></i></a>

                                        {myresult[5]}
                                        </li>
                                        <li>
                                        <i class="fa fa-phone-square" aria-hidden="true"><a href="mailto:info@example.com"></i></a>

                                        {myresult[4]}
                                        </li>
                                    </ul>
                                    <ul class="social-links">
                                        <li>
                                        <a href="index.html"><i class="icon-14"></i></a></li>
                                        <li><a href="index.html"><i class="icon-15"></i></a></li>
                                        <li><a href="index.html"><i class="icon-16"></i></a></li>
                                        <li><a href="index.html"><i class="icon-17"></i></a></li>
                                    </ul>
                                </div>
                            </div>
                        </div>
                    </div>
                </div>
            </div>
            <div class="footer-bottom">
                <div class="large-container">
                    
                </div>
            </div>
        </footer>
        <!-- main-footer end -->

        
         <!-- jequery plugins -->
    <script src="assets/js/jquery.js"></script>
    <script src="assets/js/bootstrap.min.js"></script>
    <script src="assets/js/owl.js"></script>
    <script src="assets/js/wow.js"></script>
    <script src="assets/js/validation.js"></script>
    <script src="assets/js/jquery.fancybox.js"></script>
    <script src="assets/js/appear.js"></script>
    <script src="assets/js/isotope.js"></script>
    <script src="assets/js/parallax-scroll.js"></script>
    <script src="assets/js/jquery.nice-select.min.js"></script>
    <script src="assets/js/scrolltop.min.js"></script>
    <script src="assets/js/language.js"></script>
    <script src="assets/js/jquery-ui.js"></script>
    <script src="assets/js/jquery.bootstrap-touchspin.js"></script>
    <script src="assets/js/countdown.js"></script>
    <script src="assets/js/product-filter.js"></script>
    <script src="assets/js/jquery.lettering.min.js"></script>
    <script src="assets/js/jquery.circleType.js"></script>
    <script src="assets/js/odometer.js"></script>


    <script src="assets/js/jquery.js"></script>
    <script src="assets/js/bootstrap.min.js"></script>
    <script src="assets/js/owl.js"></script>
    <script src="assets/js/wow.js"></script>
    <script src="assets/js/validation.js"></script>
    <script src="assets/js/jquery.fancybox.js"></script>
    <script src="assets/js/appear.js"></script>
    <script src="assets/js/isotope.js"></script>
    <script src="assets/js/parallax-scroll.js"></script>
    <script src="assets/js/jquery.nice-select.min.js"></script>
    <script src="assets/js/scrolltop.min.js"></script>
    <script src="assets/js/language.js"></script>
    <script src="assets/js/jquery-ui.js"></script>
    <script src="assets/js/jquery.bootstrap-touchspin.js"></script>
    <script src="assets/js/countdown.js"></script>
    <script src="assets/js/bxslider.js"></script>

    <!-- main-js -->
    <script src="assets/js/script.js"></script>


</body><!-- End of .page_wrapper -->

<!-- Mirrored from azim.hostlin.com/Kiddex/contact.html by HTTrack Website Copier/3.x [XR&CO'2014], Fri, 01 Aug 2025 04:25:19 GMT -->
</html>
""")