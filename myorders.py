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
userid=form.getvalue("userid")
query=f""" SELECT ordermaster.id,ordermaster.order_date,ordermaster.status,
order_details.ProductName,order_details.price,order_details.quantity,order_details.Photo,order_details.total FROM ordermaster
INNER JOIN order_details ON ordermaster.id=order_details.id WHERE ordermaster.userid='{userid}'"""
#print(query)
mycursor.execute(query)
myresult=mycursor.fetchall()
#print(myresult)
tr_html=''
grand_total=0
for x in myresult:
    color="black"
    if x[2]=="Pending":
        color="red"
    elif x[2]=="Completed":
        color="green"
    
    tr_html+=f'''
    
     <tr>
                                        
                                        <td><img src="html/ltr/ProductImage/{x[0]}/{x[6]}" style="width:100px;height:100px;"</td>
                                        <td>{x[3]}</td>
                                        <td>{x[4]}</td>
                                        <td>{x[5]}</td>
                                        <td>{x[7]}</td>
                                        <td style="color:{color};font-weight:bold;">{x[2]}</td>
                                        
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
                    <h2>My <span>Order</span></h2>
                </div>
                <div class="row clearfix">
                    <div class="col-lg-12 col-md-12 col-sm-12 content-side">
                       
                        <div class="table-outer mb_30">
                            <table class="cart-table">
                                <thead class="cart-header">
                                    <tr>
                                        <th>Product Image</th>
                                        <th>Product Name</th>
                                        <th>Price</th>
                                        <th>Quantity</th>
                                        <th>Total</th>
                                        <th>Status</th>
                                    </tr>    
                                </thead>
                                <tbody>
                                   {tr_html}

                                </tbody>    
                            </table>
                        </div>
                    </div>
                    
                </div>
                
            </div>
        </section>
        <!-- cart section end -->


        


       


        


       
""")
import footer
