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
query=f""" SELECT * FROM cart WHERE userid='{userid}'"""
#print(query)
mycursor.execute(query)
myresult=mycursor.fetchall()
#print(myresult)
tr_html=''
grand_total=0
for x in myresult:
    price=int(x[3])
    quantity=int(x[6])
    total=price*quantity
    grand_total+=total
    tr_html+=f'''
    
     <tr>
                                        
                                        <td><img src="html/ltr/ProductImage/{x[1]}/{x[4]}" style="width:100px;height:100px;"</td>
                                        <td>{x[2]}</td>
                                        <td>{x[3]}</td>
                                        <td>{x[6]}</td>
                                        <td>{total}</td>
                                        <td><a href="deletecartitem.py?id={x[0]}"><button class="cancel-btn"><i class="far fa-times"></i>Delete Item</a></button></td>
                                    </tr>'''
import header
print(f"""



        <!-- page-title -->
        <section class="page-title pt_40 pb_30">
            <div class="large-container">
                <ul class="bread-crumb clearfix">
                    <li><a href="index.html">Home</a></li>
                    <li>Cart</li>
                </ul>
            </div>
        </section>
        <!-- page-title -->


        <!-- cart section -->
        <section class="cart-section pb_150">
            <div class="large-container">
                <div class="sec-title centred pb_30">
                    <h2>Your <span>Cart</span></h2>
                </div>
                <div class="row clearfix">
                    <div class="col-lg-9 col-md-12 col-sm-12 content-side">
                       
                        <div class="table-outer mb_30">
                            <table class="cart-table">
                                <thead class="cart-header">
                                    <tr>
                                        <th>Product Image</th>
                                        <th>Product Name</th>
                                        <th>Price</th>
                                        <th>Quantity</th>
                                        <th>Total</th>
                                        <th>Remove</th>
                                    </tr>    
                                </thead>
                                <tbody>
                                   {tr_html}

                                </tbody>    
                            </table>
                        </div>
                    </div>
                    <div class="col-lg-3 col-md-12 col-sm-12 sidebar-side">
                        <div class="total-cart mb_30">
                            
                            <div class="shipping-cost mb_40">
                                <h4>Shipping</h4>
                                <ul class="cost-list">
                                    <li>
                                        <div class="check-box">
                                            <input class="check" type="radio" id="checkbox1" name="same" checked>
                                            <label for="checkbox1">Free Shipping</label>
                                        </div>
                                        <span class="price">00.00</span>
                                    </li>
                                    
                                </ul>
                            </div>
                            
                            <div class="total-box">
                                <h4>Total</h4>
                                <h5>{grand_total} Rs</h5>
                            </div>
                            <div class="btn-box">
                                <a href="checkout.py?userid={userid}"><button class="theme-btn btn-one" type="button">Proceed to Checkout</button></a>
                            </div>
                        </div>
                    </div>
                </div>
                
            </div>
        </section>
        <!-- cart section end -->


        


       


        


       
""")
import footer
