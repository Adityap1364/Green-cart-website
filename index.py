#!C:/Python312/python.exe
import cgi 
import cgitb 
cgitb.enable() 
#print("Contant-Type:text/html\n")
import header
import mysql.connector
mydb = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",  
    database="greenkart"
)

mycursor = mydb.cursor()
query=f""" SELECT * FROM category """
mycursor.execute(query)
myresult=mycursor.fetchall()
#print(myresult)
tr_html=''
for x in myresult:
    tr_html+=f"""
                    <div class="category-block-one">
                        <div class="inner-box">
                            <div class="image-box">
                                <div class="shape" style="background-image: url(assets/images/shape/shape83.png);"></div>
                                <figure class="image"><img src="html/ltr/CategoryImage/{x[0]}/{x[2]}" alt="" style="height:150px;border-radius:60%;width:100%;"></figure>
                            </div>
                            <h4><a href="categorydetail.py?CategoryName={x[1]}" style="color:black;">{x[1]}</a></h4>
                        </div>
                    </div>
    """
productquery=f"""SELECT * FROM product"""
#print(productquery)
mycursor.execute(productquery)
allproduct=mycursor.fetchall()
#print(allproduct)
pro_html=''
for y in allproduct:
    pro_html+=f"""
    <div class="shop-block-one">
                            <div class="inner-box">
                                <div class="image-box">
                                    <ul class="option-list clearfix">
                                        <li><a href="html/ltr/ProductImage/{y[0]}/{y[1]}"alt=""  style="height:200px;"class="lightbox-image" data-fancybox="gallery"><i class="far fa-eye"></i></a></li>
                                        <li><a class="cartLink"><i class="far fa-shopping-bag"></i></a></li>
                                        <li><a class="mywishlist" data-id="{y[0]}"><i class="far fa-heart"></i></a></li>
                                    </ul>
                                    <figure class="image"><img src="html/ltr/ProductImage/{y[0]}/{y[1]}" alt="" style="height:150px;"></figure>
                                </div>
                                <div class="lower-content">
                                    <span class="text">{y[4]}</span>
                                    
                                    <h4><a href="">{y[5]}</a></h4>
                                    <div class="price" style="margin-bottom:40px;">{y[6]}/-Rs</div>
                                    <div class="btn-box"><a href="productdetails.py?id={y[0]}"><button type="" class="theme-btn btn-one">Product Detail</button></a></div>
                                </div>
                            </div>
                        </div>
    """
dealsquery=f"""SELECT * FROM product WHERE dealsofday='1'"""
#print(dealsquery)
mycursor.execute(dealsquery)
dealsproduct=mycursor.fetchall()
#print(dealsproduct)
deals_html=''
for z in dealsproduct:
    deals_html+=f"""
    <div class="deals-block-one">
                            <div class="inner-box">
                                <div class="image-box">
                                    <figure class="image"><img src="html/ltr/ProductImage/{z[0]}/{z[1]}" alt="" style="width:300px"></figure>
                                     
                                </div>
                                <div class="content-box">
                                    <span class="text">{z[3]}</span>
                                    <h3><a href="">{z[2]}</a></h3>
                                    <h4>{z[4]}</h4>
                                    
                                     
                                    <div class="btn-box"><a href="productdetails.py?id={z[0]}"><button  class="theme-btn btn-one">product Detail</button></a></div>
                                </div>
                            </div>
                        </div>
    """
print(f"""

        <!-- banner-section -->
        <section class="banner-section">
            <div class="pattern-layer" style="background-image: url(assets/images/shape/shape-21.png);"></div>
            
            <div class="large-container">
                <div class="row align-items-center">
                    <div class="col-lg-6 col-md-12 col-sm-12 image-column">
                        <div class="image-box">
                            <figure class="image"><img src="assets/images/banner/banner-img-1.png" alt=""></figure>
                        </div>
                    </div>
                    <div class="col-lg-6 col-md-12 col-sm-12 content-column">
                        <div class="content-box">
                            <h2>The Best Kids Toy Store in the City</h2>
                            <h3>From <span>$42.99</span></h3>
                            <div class="btn-box"><a href="index.html" class="theme-btn btn-one">View Shop</a></div>
                        </div>
                    </div>
                </div>
            </div>
        </section>
        <!-- banner-section end -->


  <!-- category-section -->
        <section class="category-section centred pt_120 pb_85">
        <div class="sec-title mb_50">
                    <h2>Our <span>Categories</span></h2>
                </div>
            <div class="pattern-layer" style="background-image: url(assets/images/shape/shape-18.png);"></div>
            
            <div class="large-container">
                <div class="category-carousel owl-carousel owl-theme owl-dots-none owl-nav-none">
                    {tr_html}
                     
                     
                    
                    
                  
                </div>
            </div>
        </section>
        <!-- category-section end -->
        <!---Feture starts---->
        <div class="slide-text p_relative">
            <div class="shape float-bob-y" ></div>
            <div class="text-inner">
                <ul class="text-list">
                    <li>Free Delivery</li>
                    <li>Easy Returns</li>
                    <li>Fast Shipping</li>
                    <li>Secure Payment</li>
                    <li>Genuine Products</li>
                    <li>24/7 Support</li>
                    <li>Easy Refunds</li>
                    <li>Best Prices</li>
                    <li>Free Delivery</li>
                    <li>Easy Returns</li>
                    <li>Fast Shipping</li>
                    <li>Secure Payment</li>
                    <li>Genuine Products</li>
                    <li>24/7 Support</li>
                    <li>Easy Refunds</li>
                    <li>Best Prices</li>
                     
                     
                </ul>
            </div>
        </div>
<!-----<!---Feture end---->
<!-- all-product -->
        <section class="popular-product pb_120 centred" style="margin-top:160px;">
            
            <div class="large-container">
                <div class="sec-title mb_50">
                    <h2>Explore Products</h2>
                </div>
                <div class="inner-container">
                    <div class="popular-carousel owl-carousel owl-theme owl-dots-none">
                      {pro_html}
                         
                         
                        
                    </div>
                </div>
            </div>
        </section>
        <!-- all-product end -->
        <!-- deals-style-two -->
        <section class="deals-style-two pb_110">
            
            <div class="large-container">
                <div class="sec-title mb_50 centred">
                    <h2>Deal of <span>the Day</span></h2>
                </div>
                <div class="inner-container p_relative z_2">
                    <div class="two-item-carousel owl-carousel owl-theme owl-nav-none">
                        
                        
                   {deals_html}
                        
                        
                       
                       
                    </div>
                </div>
            </div>
        </section>
        <!-- deals-style-two end -->
        <!-- cta-section -->
        <section class="cta-section centred">
            <div class="large-container">
                <div class="inner-container">
                    <div class="shape" style="background-image: url(assets/images/shape/shape-56.png);"></div>
                    <div class="image-layer">
                        <figure class="image image-1" '><img src="assets/images/v3.jfif" alt="" style="width:250px;height:150px;margin-top:35%;"></figure>
                        <figure class="image image-2 p_absolute t_10 r_30"><img src="assets/images/v2.jfif" alt=""style="width:250px;height:150px;margin-top:15%;"></figure>
                    </div>
                    <div class="text-box">
                        <h2>Super Discount on First Purchase</h2>
                        <a href="product.py" class="theme-btn btn-one">View Products</a>
                    </div>
                </div>
            </div>
        </section>
        <!-- cta-section end -->
        <!-- testimonial-section -->
        <section class="testimonial-section style-two pt_200 pb_90">
            <div class="pattern-layer" style="background-image: url(assets/images/shape/shape-31.png);"></div>
           <div class="sec-title mb_50 centred">
                    <h2>Testimonoals</h2>
                </div>
            <div class="large-container">
                <div class="testimonial-carousel-2 owl-carousel owl-theme owl-dots-none">
                    <div class="testimonial-block-one">
                        <div class="inner-box">
                            <div class="quote-icon"><i class="icon-23"></i></div>
                            <ul class="rating"> 
                                <li><i class="icon-10"></i></li>
                                <li><i class="icon-10"></i></li>
                                <li><i class="icon-10"></i></li>
                                <li><i class="icon-10"></i></li>
                                <li><i class="icon-10"></i></li>
                            </ul>
                            <p>"I recently ordered vegetables from GreenKart and I am extremely satisfied with the overall experience. The vegetables were very fresh, clean, and of high quality. The delivery was quick and arrived on time. The packaging was also neat and hygienic."</p>
                            <div class="author-box">
                                <figure class="thumb-box"><img src="assets/images/iconfemale.jpeg" alt=""></figure>
                                <div class="inner">
                                    <h4>Riya Sharma</h4>
                                    
                                </div>
                            </div>
                        </div>
                    </div>
                    <div class="testimonial-block-one">
                        <div class="inner-box">
                            <div class="quote-icon"><i class="icon-23"></i></div>
                            <ul class="rating"> 
                                <li><i class="icon-10"></i></li>
                                <li><i class="icon-10"></i></li>
                                <li><i class="icon-10"></i></li>
                                <li><i class="icon-10"></i></li>
                                <li><i class="icon-10"></i></li>
                            </ul>
                            <p>"GreenKart is a very convenient platform for buying vegetables online. The prices are reasonable and the quality is really good. I especially liked how easy it is to place an order. The delivery service is fast and reliable. This has made my daily shopping much easier. I am very happy with their service."</p>
                            <div class="author-box">
                                <figure class="thumb-box"><img src="assets/images/iconmale.png" alt=""></figure>
                                <div class="inner">
                                    <h4>Amit Patil</h4>
                                    
                                </div>
                            </div>
                        </div>
                    </div>
                    <div class="testimonial-block-one">
                        <div class="inner-box">
                            <div class="quote-icon"><i class="icon-23"></i></div>
                            <ul class="rating"> 
                                <li><i class="icon-10"></i></li>
                                <li><i class="icon-10"></i></li>
                                <li><i class="icon-10"></i></li>
                                <li><i class="icon-10"></i></li>
                                <li><i class="icon-10"></i></li>
                            </ul>
                            <p>"I love shopping from GreenKart because they always provide fresh and organic vegetables. The user interface of the website is simple and easy to use. The vegetables are well packed and delivered safely. It saves my time and effort of going to the market. I highly recommend GreenKart to everyone."</p>
                            <div class="author-box">
                                <figure class="thumb-box"><img src="assets/images/iconfemale.jpeg" alt=""></figure>
                                <div class="inner">
                                    <h4>Sneha Kulkarni</h4>
                                    
                                </div>
                            </div>
                        </div>
                    </div>
                </div>
            </div>
        </section>
        <!-- testimonial-section end -->

        <!--Scroll to top-->
        <div class="scroll-to-top">
            <svg class="scroll-top-inner" viewBox="-1 -1 102 102">
                <path d="M50,1 a49,49 0 0,1 0,98 a49,49 0 0,1 0,-98" />
            </svg>
        </div>

        
      

""")
print("""
<script>
document.addEventListener('DOMContentLoaded', function () {
  const cartLinks = document.querySelectorAll('.cartLink');

  cartLinks.forEach(function (link) {
    link.addEventListener('click', function () {
      let userId = localStorage.getItem('id');
    

      window.location.href = 'cartdetail.py?userid=' + userId;
    });
  });
});
</script>
""")
print("""
<script>
document.addEventListener('DOMContentLoaded', function () {
  const mywishlist = document.querySelectorAll('.mywishlist');

  mywishlist.forEach(function (link) {
    link.addEventListener('click', function () {
      let userId = localStorage.getItem('id');
      let productId = this.getAttribute('data-id');

      window.location.href = 'mywishlist.py?userid=' + userId + '&proid=' + productId;
    });
  });
});
</script>
""")
import footer

