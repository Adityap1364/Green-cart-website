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
id=form.getvalue("id")
#print(id)
query=f""" SELECT * FROM product WHERE id='{id}' """
#print(query)
mycursor.execute(query)
myresult=mycursor.fetchone()
#print(myresult)
CategoryName=myresult[5]
#print(CategoryName)
query1=f"""SELECT * FROM product WHERE CategoryName='{CategoryName}'"""
#print(query1)
mycursor.execute(query1)
myresult1=mycursor.fetchall()
#print(myresult1)
reviewquery=f""" SELECT * FROM review WHERE accept='{1}'"""
mycursor.execute(reviewquery)
output=mycursor.fetchall()
r_html=''
for z in output:
    r_html+=f"""
    <div class="single-review">
                                        <div class="upper-box">
                                            <div class="info-box">
                                                
                                                <div class="inner">
                                                    <h4>{z[2]}</h4>
                                                    <span class="date">{z[5]}</span>
                                                </div>
                                            </div>
                                             
                                        </div>
                                        <ul class="rating">
                                            <li><i class="icon-10"></i></li>
                                            <li><i class="icon-10"></i></li>
                                            <li><i class="icon-10"></i></li>
                                            <li><i class="icon-10"></i></li>
                                            <li><i class="icon-10"></i></li>
                                        </ul>
                                        <p>{z[1]}</p>
                                         
                                       
                                    </div>
                                    
    """
    
                                    
    
tr_html=''
for x in myresult1:
    tr_html+=f"""
    <div class="shop-block-one">
                        <div class="inner-box">
                            <div class="image-box">
                                 
                                <figure class="image"><img src="html/ltr/ProductImage/{x[0]}/{x[1]}" alt="" style="height:150px;"></figure>
                            </div>
                            <div class="lower-content">
                                <span class="text">{x[5]}</span>
                                 
                                <h4><a href="">{x[4]}</a></h4>
                                <div class="price">{x[6]} Rs</div>
                            </div>
                            
                                           <a href="productdetails.py?id={x[0]}"><button class="theme-btn btn-one" type="button">Product Details</button></a>
                                        
                        </div>
                    </div>
    """
import header
print(f"""



       <!-- shop-details -->
        <section class="shop-details pt_70 pb_120">
            <div class="large-container">
                <div class="product-details-content mb_80">
                    <div class="row clearfix">
                        <div class="col-lg-6 col-md-12 col-sm-12 image-column">
                            <div class="bxslider">
                                <div class="slider-content">
                                    <div class="image-inner">
                                        <div class="image-box">
                                            <figure class="image"><a href="html/ltr/ProductImage/{myresult[0]}/{myresult[1]}" class="lightbox-image" data-fancybox="gallery">
                                            <img src="html/ltr/ProductImage/{myresult[0]}/{myresult[1]}" alt=""></a></figure>
                                        </div>
                                        <div class="slider-pager">
                                            <ul class="thumb-box">
                                                <li>
                                                    <a class="active" data-slide-index="0" href="#"><figure><img src="html/ltr/ProductImage/{myresult[0]}/{myresult[1]}" alt=""></figure></a>
                                                </li>
                                                <li>
                                                    <a data-slide-index="1" href="#"><figure><img src="html/ltr/ProductImage/{myresult[0]}/{myresult[2]}" alt=""></figure></a>
                                                </li>
                                                <li>
                                                    <a data-slide-index="2" href="#"><figure><img src="html/ltr/ProductImage/{myresult[0]}/{myresult[3]}" alt=""></figure></a>
                                                </li>
                                                
                                            </ul>
                                        </div>
                                    </div>
                                </div>
                                <div class="slider-content">
                                    <div class="image-inner">
                                        <div class="image-box">
                                            <figure class="image"><a href="html/ltr/ProductImage/{myresult[0]}/{myresult[2]}" class="lightbox-image" data-fancybox="gallery">
                                            <img src="html/ltr/ProductImage/{myresult[0]}/{myresult[2]}" alt=""></a></figure>
                                        </div>
                                        <div class="slider-pager">
                                            <ul class="thumb-box">
                                                <li>
                                                    <a class="active" data-slide-index="0" href="#"><figure><img src="html/ltr/ProductImage/{myresult[0]}/{myresult[1]}" alt=""></figure></a>
                                                </li>
                                                <li>
                                                    <a data-slide-index="1" href="#"><figure><img src="html/ltr/ProductImage/{myresult[0]}/{myresult[2]}" alt=""></figure></a>
                                                </li>
                                                <li>
                                                    <a data-slide-index="2" href="#"><figure><img src="html/ltr/ProductImage/{myresult[0]}/{myresult[3]}" alt=""></figure></a>
                                                </li>
                                                
                                            </ul>
                                        </div>
                                    </div>
                                </div>
                                <div class="slider-content">
                                    <div class="image-inner">
                                        <div class="image-box">
                                            <figure class="image"><a href="html/ltr/ProductImage/{myresult[0]}/{myresult[3]}" class="lightbox-image" data-fancybox="gallery">
                                            <img src="html/ltr/ProductImage/{myresult[0]}/{myresult[3]}" alt=""></a></figure>
                                        </div>
                                        <div class="slider-pager">
                                            <ul class="thumb-box">
                                                <li>
                                                    <a class="active" data-slide-index="0" href="#"><figure><img src="html/ltr/ProductImage/{myresult[0]}/{myresult[1]}" alt=""></figure></a>
                                                </li>
                                                <li>
                                                    <a data-slide-index="1" href="#"><figure><img src="html/ltr/ProductImage/{myresult[0]}/{myresult[2]}" alt=""></figure></a>
                                                </li>
                                                <li>
                                                    <a data-slide-index="2" href="#"><figure><img src="html/ltr/ProductImage/{myresult[0]}/{myresult[3]}" alt=""></figure></a>
                                                </li>
                                                 
                                            </ul>
                                        </div>
                                    </div>
                                </div>
                                 
                            </div>
</div>
                               
                        <div class="col-lg-6 col-md-12 col-sm-12 content-column">
                            <div class="content-box ml_30">
                                <span class="upper-text">{myresult[5]}</span>
                                <h2>{myresult[4]}</h2>
                                <h3>{myresult[6]} Rs/- </h3>
                                <ul class="rating pb_10"> 
                                    <li><i class="icon-10"></i></li>
                                    <li><i class="icon-10"></i></li>
                                    <li><i class="icon-10"></i></li>
                                    <li><i class="icon-10"></i></li>
                                    <li><i class="icon-10"></i></li>
                                    <li><span>(5.0)</span></li>
                                </ul>
                                <div class="text-box mb_30">
                                    
                                    <p>{myresult[5]}</p>
                                </div>
                                <form action="cart.py" method="POST">
                                <input type=hidden id="proid" name="proid" value="{myresult[0]}">
                                <input type=hidden id="ProductName" name="ProductName" value="{myresult[4]}">
                                <input type=hidden id="Price" name="Price" value="{myresult[6]}">
                                <input type=hidden id="Photo" name="Photo" value="{myresult[1]}">
                                <input type=hidden id="userid" name="userid">
                                <div style="margin-bottom:30px;">
                                <lable>Enter Quantity</lable>
                                <input type="text" name="quantity" id="quantity" class="form-group" style="border:1px solid black" required>
                                </div>
                                
                                
                                <div class="addto-cart-box mb_40"> 
                                    <ul class="clearfix">
                                    
                                        <div class="col-lg-12 col-md-12 col-sm-12 form-group message-btn">
                                            <button type="submit" class="theme-btn btn-one" name="submit-form">Add To Cart</button>
                                        </div>
                                        </form>
                                       
                                    </ul>
                                </div>
                               
                            </div>
                        </div>
                        <!--------------Review start------------------>
  <div class="product-discription">
                    <div class="tabs-box">
                        <div class="tab-btn-box">
                            <ul class="tab-btns tab-buttons">
                                   <li class="tab-btn active-btn" data-tab="#tab-1">Reviews</li>
                               
                                 </ul>
                        </div>
                        <div class="tabs-content">
                             
                            <div class="tab" id="tab-1">
                                <div class="review-content pt_40">
                                    {r_html}
                                    <div class="customer-review">
                                         
                                        
                                        <div class="form-inner">
                                            <form method="post" action="reviewBackEnd.py">
                                                <div class="form-group">
                                                    <label>Write Your Review <span>*</span></label>
                                                    <input type="text" name="message" id="message" placeholder="Enter Your Message">
                                                </div>
                                                 
                                                <div class="form-group">
                                                    <label>Your Name <span>*</span></label>
                                                    <input type="text" name="name" id="name">
                                                </div>
                                                <div class="form-group">
                                                    <label>Email   <span>*</span></label>
                                                    <input type="email" name="email" id="email">
                                                </div>
                                                <div class="form-group">
                                                    <label >Phone No <span>*</span></label>
                                                    <input type="text" name="phone" id="email">
                                                </div>
                                                <div class="form-group">
                                                    <label >Your Address <span>*</span></label>
                                                    <input type="text" name="address" id="address">
                                                </div>
                                                 
                                                <div class="message-btn">
                                                    <button type="submit" class="theme-btn btn-one">Submit Review</button>
                                                </div>
                                            </form>
                                        </div>
                                    </div>
                                </div>
                            </div>
                          
                        </div>
                    </div>
                </div>
<!-------------------------review End----------------->
                    </div>
                </div>
                
            </div>
        </section>
        <!-- related-product -->
        <section class="related-product centred pb_90">
            <div class="large-container">
                <div class="sec-title mb_50">
                    <h2>Related <span>Products</span></h2>
                </div>
                <div class="inner-container clearfix">


                    {tr_html}
                     
                </div>
            </div>
        </section>
        <!-- related-product end -->
        <!-- shop-details end -->


        <!--Scroll to top-->
        <div class="scroll-to-top">
            <svg class="scroll-top-inner" viewBox="-1 -1 102 102">
                <path d="M50,1 a49,49 0 0,1 0,98 a49,49 0 0,1 0,-98" />
            </svg>
        </div>
        
    </div>

 <!-- main-footer -->
 <script>
 let userid=localStorage.getItem("id");
 document.getElementById("userid").value=userid;
 </script>
        
""")
import footer


