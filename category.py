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
mycursor = mydb.cursor()
query=f"""SELECT * FROM category"""
#print(query)
mycursor.execute(query)
myresult=mycursor.fetchall()  
#print(myresult)
tr_html=''
for x in myresult:
    tr_html+=f'''
     <div class="col-lg-4 col-md-6 col-sm-12 news-block">
                                    <div class="news-block-one">
                                        <div class="inner-box">
                                            <div class="image-box">
                                                <figure class="image"><a href=""><img src="html/ltr/CategoryImage/{x[0]}/{x[2]}" alt="" style="height:300px;"></a></figure>
                                                <figure class="overlay-image"><a href=""><img src="html/ltr/CategoryImage/{x[0]}/{x[2]}" alt="" style="height:300px;"></a></figure>
                                                 
                                            </div>
                                            <div class="lower-content">
                                                <h3 style="text-align:center;"><a href="">{x[1]}</a></h3>
                                                <div style="text-align:center;margin-top:20px;"><a href="categorydetail.py?CategoryName={x[1]}"> <button class="theme-btn btn-one"> Show More</button></a></div>
                                            </div>
                                        </div>
                                    </div>
                                </div>'''
import header
print(f"""
 <!-- page-title -->
        <section class="page-title pt_40 pb_30">
            <div class="large-container">
                <ul class="bread-crumb clearfix">
                    <li><a href="index.html">Home</a></li>
                    <li>Blog Grid</li>
                </ul>
            </div>
        </section>
        <!-- page-title -->
<section class="sidebar-page-container blog-grid pb_120">
            <div class="large-container">
                <div class="sec-title centred mb_50">
                    <h2><span>Our Categories</span></h2>
                </div>
                <div class="row clearfix">
                    <div class="col-xl-12 col-lg-12 col-md-12 content-side">
                        <div class="blog-grid-content">
                            <div class="row clearfix">
                                {tr_html}
                               

                                
                            </div>
                        </div>
                    </div>
                </div>
            </div>
        </section>

""")
import footer     
