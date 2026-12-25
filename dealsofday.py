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
#print(mydb)
mycursor = mydb.cursor()
query=f""" SELECT * FROM product WHERE dealsofday='1'"""
#print(query)
mycursor.execute(query)
myresult=mycursor.fetchall()
#print(myresult)
tr_html=''
for x in myresult:
     tr_html+=f"""
   
    <div class="shop-block-one">
                                            <div class="inner-box">
                                                <div class="image-box">
                                                    <ul class="option-list clearfix">
                                                        <li><a href="html/ltr/ProductImage/{x[0]}/{x[1]}"alt=""  style="height:200px;"class="lightbox-image" data-fancybox="gallery"><i class="far fa-eye"></i></a></li>
                                                        <li><a class="cartLink"><i class="far fa-shopping-bag"></i></a></li>
                                                        <li><a class="mywishlist" data-id="{x[0]}"><i class="far fa-heart"></i></a></li>
                                                    </ul>
                                                    <figure class="image"><img src="html/ltr/ProductImage/{x[0]}/{x[1]}" alt="" style="height:200px;"></figure>
                                                </div>
                                                <div class="lower-content">
                                                    <span class="text"">{x[5]}</span>
                                                   
                                                    <h4><a href="productdetails.py" style="font-size:18px;">{x[4]}</a></h4>
                                                    <div class="price">{x[6]} Rs/-</div>
                                                </div>
                                                    <div class="col-lg-12 col-md-12 col-sm-12 form-group message-btn">
                                                     <a href="productdetails.py?id={x[0]}"><button type="submit" class="theme-btn btn-one" name="submit-form">Product Detail</button></a>
                                                    </div>
                                                </div>
                                                </div>
                                            
                                            
                                        
                                        
                                        
                                        """

import header
print(f"""



        <!-- page-title -->
        <section class="page-title pt_40 pb_30">
            <div class="large-container">
                <ul class="bread-crumb clearfix">
                    <li><a href="index.html">Home</a></li>
                    <li>Shop</li>
                </ul>
            </div>
        </section>
        <!-- page-title -->


        <!-- shop-page-section -->
        <section class="shop-page-section pt_60 pb_120">
            <div class="large-container">
            <!----- Prtoduct sorting------>
            <div class="item-shorting">
                                 
                                <div class="right-column">
                                    <div class="short-box mr_30">
                                        <p style="color:black;">Sort:</p>
                                        <div class="select-box">
                                             
                                            <ul class="tab-btns product-tab-btns" style="display:flex;">
                            <a href="product.py"><li class="p-tab-btn active-btn" style="background-color: gray;color: white;padding: 10px;">All Products</li></a>
                            <a href="lowtohighprice.py"><li class="p-tab-btn" style="background-color: gray;color: white;padding: 10px;margin-left:10px;">Low To High Price</li></a>
                            <a href="hightolowprice.py"><li class="p-tab-btn" style="background-color: gray;color: white;padding: 10px;margin-left:10px;">High To low Price</li></a>
                           <a href="dealsofday.py"><li class="p-tab-btn" style="background-color: gray;color: white;padding: 10px;margin-left:10px;">Deals Of The Day</li></a>
                             
                        </ul>
                                        </div>
                                    </div>
                                     
                                </div>
                            </div>
            <!------product sorting end--------------->
                <div class="item-shorting">
                    
                    
                        
            
                
                </div>
                <div class="our-shop fluid">
                    <div class="wrapper grid">
                        <div class="shop-grid-content">
                            <div class="inner-container clearfix">
                               
                               {tr_html}
                                
                            </div>
                        </div>
                    </div>
                </div>
            </div>
        </section>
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