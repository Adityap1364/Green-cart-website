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
                    <li>About us</li>
                </ul>
            </div>
        </section>
        <!-- page-title -->


        <!-- about-section -->
        <section class="about-section pb_120">
            <div class="col-md-12">
                        <div class="row">
                    <div class="col-md-6">
                        <img src="assets/images/v2.jfif" style="height: 450px;" alt="">
                    </div>
                        
            
                            
                
                
                    <div class=" col-md-6">
                        
                                <h2 style="text-align: center;color:#4CAF50;">About Us</h2><br>
                                <p style="font-size: 20px;">{myresult[7]}</p>
                           
        
                    </div>
                 
            </div>
                
            
        
        </section>
        <!-- about-section end -->


        <div class="slide-text style-two home-3 p_relative">
            <div class="pattern-layer float-bob-y"></div>
            <div class="text-inner">
                <ul class="text-list">
                    <li>Leafy Vegetables</li>
                    <li>Root Vegetables</li>
                    <li>Stem Vegetables</li>
                    <li>Bulb Vegetables</li>
                    <li>Flower Vegetables</li>
                    <li>Fruit Vegetables</li>
                    <li>Seed Vegetables</li>
                    <li>Tuber Vegetables</li>
                    
                </ul>
            </div>
        </div>


        

        <!-- testimonial-section -->
        <section class="testimonial-section about-page mt_50">
            <div class="pattern-layer"></div>
            <div class="outer-container pt_100 p_relative">
                
                <div class="testimonial-carousel owl-carousel owl-theme owl-dots-none owl-nav-none">
                    <div class="testimonial-block-one">
                        <div class="inner-box">
                            <h4>Rajesh Sharma</h4>
                            
                            <ul class="rating"> 
                                <li><i class="icon-10"></i></li>
                                <li><i class="icon-10"></i></li>
                                <li><i class="icon-10"></i></li>
                                <li><i class="icon-10"></i></li>
                                <li><i class="icon-10"></i></li>
                                <li><span>(5)</span></li>
                            </ul>
                            <p>I am extremely happy with the quality of vegetables provided. All the vegetables were fresh, clean, and well-packed. The delivery was also on time, which made my experience even better.</p>
                            <div class="author-box">
                                
                                 <img src="assets/images/iconmale.png">
                                <div class="inner">
                                    <h4><a href="shop-details.html">Fresh from Farm to Your Home</a></h4>
                                    
                                </div>
                            </div>
                        </div>
                    </div>
                    <div class="testimonial-block-one">
                        <div class="inner-box">
                            <h4>Amit Patil</h4>
                            
                            <ul class="rating"> 
                                <li><i class="icon-10"></i></li>
                                <li><i class="icon-10"></i></li>
                                <li><i class="icon-10"></i></li>
                                <li><i class="icon-10"></i></li>
                                <li><i class="icon-10"></i></li>
                                <li><span>(4)</span></li>
                            </ul>
                            <p>This is one of the best platforms to buy vegetables online. The prices are reasonable and the quality is always top-notch. I have ordered multiple times and never faced any issues. The service is reliable and customer-friendly.</p>
                            <div class="author-box">
                               <img src="assets/images/iconmale.png">
                                <div class="inner">
                                    <h4><a href="shop-details.html">Eat Fresh Stay Healthy</a></h4>
                                    
                                </div>
                            </div>
                        </div>
                    </div>
                    <div class="testimonial-block-one">
                        <div class="inner-box">
                            <h4>Kiran More</h4>
                            
                            <ul class="rating"> 
                                <li><i class="icon-10"></i></li>
                                <li><i class="icon-10"></i></li>
                                <li><i class="icon-10"></i></li>
                                <li><i class="icon-10"></i></li>
                                <li><i class="icon-10"></i></li>
                                <li><span>(4.7)</span></li>
                            </ul>
                    <p>Amazing service! The vegetables were fresh, organic, and reasonably priced. I am very impressed with the overall experience. It saves a lot of time and effort. I will surely recommend this to my friends and family.</p>
                            <div class="author-box">
                            <img src="assets/images/iconmale.png">
                                <div class="inner">
                                    <h4><a href="shop-details.html">Farm Fresh Goodness Delivered</a></h4>
                                    
                                </div>
                            </div>
                        </div>
                    </div>
                    <div class="testimonial-block-one">
                        <div class="inner-box">
                            <h4>Rahul Verma</h4>
                            
                            <ul class="rating"> 
                                <li><i class="icon-10"></i></li>
                                <li><i class="icon-10"></i></li>
                                <li><i class="icon-10"></i></li>
                                <li><i class="icon-10"></i></li>
                                <li><i class="icon-10"></i></li>
                                <li><span>(5)</span></li>
                            </ul>
                            <p>The packaging was very neat and hygienic. All vegetables were delivered in perfect condition. It is very convenient to order from here instead of going to the market. Overall, a great experience!</p>
                            <div class="author-box">
                            <img src="assets/images/iconmale.png">
                                <div class="inner">
                                    <h4><a href="shop-details.html">Bringing Nature to Your Plate</a></h4>
                                    
                                </div>
                            </div>
                        </div>
                    </div>
                    <div class="testimonial-block-one">
                        <div class="inner-box">
                            <h4>Suraj Deshmukh</h4>
                            
                            <ul class="rating"> 
                                <li><i class="icon-10"></i></li>
                                <li><i class="icon-10"></i></li>
                                <li><i class="icon-10"></i></li>
                                <li><i class="icon-10"></i></li>
                                <li><i class="icon-10"></i></li>
                                <li><span>(4.9)</span></li>
                            </ul>
                            <p>I really loved the variety of vegetables available here. Everything from leafy vegetables to root vegetables was fresh and of good quality. The ordering process is very simple and smooth. I will definitely continue using this service in the future.</p>
                            <div class="author-box">
                                <img src="assets/images/iconmale.png">
                                <div class="inner">
                                    <h4><a href="shop-details.html">Pure, Fresh, and Natural Every Day</a></h4>
                                    
                                </div>
                            </div>
                        </div>
                    </div>
                </div>
            </div>
        </section>
        <!-- testimonial-section end -->


        <!-- highlights-section -->
        <section class="highlights-section pt_0">
            <div class="large-container">
                <div class="inner-container">
                    <ul class="list-item clearfix">
                        <li>
                            <div class="single-item">
                                <div class="icon-box"><img src="assets/images/icons/icon-2.png" alt=""></div>
                                <h5>Same day Product Delivery</h5>
                            </div>
                        </li>
                        <li>
                            <div class="single-item">
                                <div class="icon-box"><img src="assets/images/icons/icon-3.png" alt=""></div>
                                <h5>100% Customer Satisfaction</h5>
                            </div>
                        </li>
                        <li>
                            <div class="single-item">
                                <div class="icon-box"><img src="assets/images/icons/icon-4.png" alt=""></div>
                                <h5>Help and access is our mission</h5>
                            </div>
                        </li>
                        <li>
                            <div class="single-item">
                                <div class="icon-box"><img src="assets/images/icons/icon-5.png" alt=""></div>
                                <h5>100% quality Toy Accessories</h5>
                            </div>
                        </li>
                        <li>
                            <div class="single-item">
                                <div class="icon-box"><img src="assets/images/icons/icon-6.png" alt=""></div>
                                <h5>24/7 Support for Clients</h5>
                            </div>
                        </li>
                    </ul>
                </div>
            </div>
        </section>
        <!-- highlights-section end -->


       


       


        


       


        <!--Scroll to top-->
        <div class="scroll-to-top">
            <svg class="scroll-top-inner" viewBox="-1 -1 102 102">
                <path d="M50,1 a49,49 0 0,1 0,98 a49,49 0 0,1 0,-98" />
            </svg>
        </div>
    
    </div>
""")
import footer



    


