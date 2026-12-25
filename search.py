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
form=cgi.FieldStorage()
#print(form)
search=form.getvalue('search')
#print(search)
query=f""" SELECT * FROM product WHERE ProductName LIKE '%{search}%'OR CategoryName LIKE '%{search}%' """
#print(query)
mycursor.execute(query)
myresult=mycursor.fetchall()
#print(myresult)
tr_html=''
if myresult:
    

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
                                                    <span class="text"">{x[3]}</span>
                                                   
                                                    <h4><a href="productdetails.py" style="font-size:18px;">{x[2]}</a></h4>
                                                    <div class="price">{x[4]} Rs/-</div>
                                                </div>
                                                    <div class="col-lg-12 col-md-12 col-sm-12 form-group message-btn">
                                                     <a href="productdetails.py?id={x[0]}"><button type="submit" class="theme-btn btn-one" name="submit-form">Product Detail</button></a>
                                                    </div>
                                                </div>
                                                </div>
                                            
                                            
                                        
                                        
                                        
                                        """
else:
    tr_html=f"""
    <div style="text-align:center;width:100%;padding:50px;">
    <h2 style="color:red;">No Products Found For"{search}"</h2>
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