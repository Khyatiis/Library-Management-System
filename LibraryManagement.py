import mysql.connector as sqltor

#ISBN

def isbninfo_add():
    
    isbn_no=input("Enter ISBN number:")
    isbn_name=input("Enter ISBN name:")
    insert_isbn= "insert into ISBN values('"+isbn_no+"','"+isbn_name+"')"
    
    con=sqltor.connect (host="localhost",user="root", database="library")
    cur=con.cursor()
    try:
        cur.execute(insert_isbn)
        con.commit()
        print("Success")
    except:
        print("Error")

def isbninfo_search():
    
    isbn_name=input("Enter ISBN Name:")
    search_isbn= "select * from ISBN where ISBN_name='%s'" %(isbn_name, )
    
    con=sqltor.connect (host="localhost",user="root", database="library")
    cursor=con.cursor()
    cursor.execute(search_isbn)
    data=cursor.fetchall()
    for row in data:
        print(row)
    
def isbninfo_delete():
    
    isbn_no=input("Enter ISBN Number:")
    delete_isbn= "DELETE FROM ISBN where ISBN_NO='{}'".format(isbn_no) 
    
    con=sqltor.connect (host="localhost",user="root", database="library")
    cursor=con.cursor()
    cursor.execute(delete_isbn)
    con.commit()
    print("Rows affected:", cursor.rowcount)

#Manage Books

def add_bookdetails():
    
    book_name=input("Enter Book Name:")
    author=input("Enter Author of the Book:")
    publication=input("Enter the name of Publication:")
    price=input("Enter the Price of Book:")
    purchase_date=input("Enter the date of Purchase:")
    isbn_no=input("Enter ISBN Number:")
    insert_book="insert into BOOK_MASTER values('{}','{}','{}',{},'{}','{}')".format(book_name, author, publication, price, purchase_date.strftime('%Y-%m-%d'), isbn_no)
    
    con=sqltor.connect (host="localhost", user="root", database="library")
    cursor=con.cursor()
    try:
        cursor.execute(insert_book)
        con.commit()
        print("Success")
    except:
        print("Error")

def search_bookdetails():
    
    book_name=input("Enter the name of a Book:")
    author=input("Enter the Author of the Book:")
    search_book="Select * from BOOK_MASTER where Book_name='{}' and Author='{}'".format(book_name, author)
    
    con=sqltor.connect (host="localhost",user="root", database="library")
    cursor=con.cursor()
    cursor.execute(search_book)
    data=cursor.fetchall()
    for row in data:
        print(row)

def update_bookdetails():
    
    isbn_no=input("Enter ISBN number of the book of wich you would like to change details:")
    view_book="select * from BOOK_MASTER where ISBN_no='{}'".format(isbn_no)
    con=sqltor.connect (host="localhost",user="root", database="library")
    cursor=con.cursor()
    cursor.execute(view_book)
    data=cursor.fetchall()
    for row in data:
        print(row)
    
    def update_bookname():
        
        isbn_no=input("Enter ISBN number of the book of wich you would like to change details:")
        book_name=input("Enter book name:")
        update_bn="update BOOK_MASTER  SET book_name='{}' where ISBN_no='{}'".format(book_name, isbn_no)
        
        con=sqltor.connect (host="localhost", user="root", database="library")
        cursor=con.cursor()
        try:
            cursor.execute(update_bn)
            con.commit()
            print("Success")
        except:
            print("Error")
    
    def update_author():
        
        isbn_no=input("Enter ISBN number of the book of wich you would like to change details:")
        author=input("Enter Author of the Book:")
        update_a="update BOOK_MASTER SET Author='{}' where ISBN_no='{}'".format(author, isbn_no)
        
        con=sqltor.connect (host="localhost", user="root", database="library")
        cursor=con.cursor()
        try:
            cursor.execute(update_a)
            con.commit()
            print("Success")
        except:
            print("Error")
        
    def update_publication():
        
        isbn_no=input("Enter ISBN number of the book of wich you would like to change details:")
        publication=input("Enter the name of Publication:")
        update_p="update BOOK_MASTER SET Publication='{}' where ISBN_no='{}'".format(publication, isbn_no)
        
        con=sqltor.connect (host="localhost", user="root", database="library")
        cursor=con.cursor()
        try:
            cursor.execute(update_p)
            con.commit()
            print("Success")
        except:
            print("Error")
            
    def update_price():
        
        isbn_no=input("Enter ISBN number of the book of wich you would like to change details:")
        price=input("Enter the Price of Book:")
        update_pr="update BOOK_MASTER SET price='{}' where ISBN_no='{}'".format(price, isbn_no)
        
        con=sqltor.connect (host="localhost", user="root", database="library")
        cursor=con.cursor()
        try:
            cursor.execute(update_pr)
            con.commit()
            print("Success")
        except:
            print("Error")
        
    def update_purdate():
        
        isbn_no=input("Enter ISBN number of the book of wich you would like to change details:")
        purchase_date=input("Enter the date of Purchase:")
        update_prdate="update BOOK_MASTER SET Purchase_date='{}' where ISBN_no='{}'".format(purchase_date, isbn_no)
        
        con=sqltor.connect (host="localhost", user="root", database="library")
        cursor=con.cursor()
        try:
            cursor.execute(update_prdate)
            con.commit()
            print("Success")
        except:
            print("Error")
    
    print("Which details would you like to change:")
    print("1. Book Name")
    print("2. Author")
    print("3. Publication")
    print("4. Price")
    print("5. Purchase Date")
    print("6. Back to menu")
    ch1=int(input("Enter your choice (1-6):"))
    if ch1==1:
        update_bookname()
    elif ch1==2:
        update_author()
    elif ch1==3:
        update_publication()
    elif ch1==4:
        update_price()
    elif ch1==5:
        update_purdate()
    elif ch1==6:
        main()
    else:
        print("Invalid Choice!")
            
def delete_bookdetails():
    
    isbn_no=input("Enter ISBN number of the book which is to be deleted:")
    delete_book= "Delete from BOOK_MASTER where ISBN_NO='{}'".format(isbn_no) 
    
    con=sqltor.connect (host="localhost",user="root", database="library")
    cursor=con.cursor()
    cursor.execute(delete_book)
    con.commit()
    print("Rows affected:", cursor.rowcount)

#Manage Students

def add_studentdetails():
    
    stu_admin=input("Enter Admin Number:")
    stu_name=input("Enter name of the student:")
    stu_address=input("Enter address of the student:")
    stu_dob=input("Enter date of birth of student:")
    add_student="insert into STUDENT_MASTER values('"+stu_admin+"', '"+stu_name+"', '"+stu_address+"', '"+stu_dob+"')"


    con=sqltor.connect (host="localhost", user="root", database="library")
    cursor=con.cursor()
    try:
        cursor.execute(add_student)
        con.commit()
        print("Success")
    except:
        print("Error")
        
def search_studentdetails():
    
    stu_admin=input("Enter Admin number of the student:")
    search_student="Select * from STUDENT_MASTER where Admin='{}'".format(stu_admin, )
    
    con=sqltor.connect (host="localhost",user="root", database="library")
    cursor=con.cursor()
    cursor.execute(search_student)
    data=cursor.fetchall()
    for row in data:
        print(row)

def update_studentdetails():
    
    stu_admin=input("Enter Admin number of the student:")
    view_stuinfo="Select * from STUDENT_MASTER where Admin='{}'".format(stu_admin, )
    
    con=sqltor.connect (host="localhost",user="root", database="library")
    cursor=con.cursor()
    cursor.execute(view_stuinfo)
    data=cursor.fetchall()
    for row in data:
        print(row)
        
    def update_stuname():
        
        stu_admin=input("Enter Admin number of the student:")
        stu_name=input("Enter name of the student:")
        update_sname="update STUDENT_MASTER Sname='{}' where Admin='{}'".format(stu_name, stu_admin)
        
        con=sqltor.connect (host="localhost", user="root", database="library")
        cursor=con.cursor()
        try:
            cursor.execute(update_sname)
            con.commit()
            print("Success")
        except:
            print("Fail")

    def update_stuaddress():
        
        stu_admin=input("Enter Admin number of the student:")
        stu_address=input("Enter address of the student:")
        update_saddress="update STUDENT_MASTER SET Address='{}' where Admin='{}'".format(stu_address, stu_admin)
        
        con=sqltor.connect (host="localhost", user="root", database="library")
        cursor=con.cursor()
        try:
            cursor.execute(update_saddress)
            con.commit()
            print("Success")
        except:
            print("Fail")

    def update_studob():
        
        stu_admin=input("Enter Admin number of the student:")
        stu_dob=input("Enter date of birth of student:")
        update_sdob="update STUDENT_MASTER SET DOB='{}' where Admin='{}'".format(stu_dob, stu_admin)
        
        con=sqltor.connect (host="localhost", user="root", database="library")
        cursor=con.cursor()
        try:
            cursor.execute(update_sdob)
            con.commit()
            print("Success")
        except:
            print("Fail")

    print("Which student info would you like to update")
    print("1. Name")
    print("2. Address")
    print("3. Date of Birth")
    print("4. Back to menu")
    ch2=int(input("Enter your choice (1-4):"))
    if ch2==1:
        update_stuname()
    elif ch2==2:
        update_stuaddress()
    elif ch2==3:
        update_studob()
    elif ch2==4:
        main()
    else:
        print("Invalid Choice!")
        
def delete_studentdetails():
    
    stu_admin=input("Enter Admin number of the student which is to be deleted:")
    delete_book= "Delete from STUDENT_MASTER where Admin='{}'".format(stu_admin) 
    
    con=sqltor.connect (host="localhost",user="root", database="library")
    cursor=con.cursor()
    cursor.execute(delete_book)
    con.commit()
    print("Rows affected:", cursor.rowcount)
    
#Book transaction

def issue_book():
    
    stu_admin=input("Enter the Admin number of the student:")
    isbn_no=input("Enter ISBN number of the book which is to be issued:")
    book_name=input("Enter Book Name:")
    status=input("Enter book status:")
    issue_date=input("Enter date of issue:")
    issue_b="insert into TRANSACTION_MASTER (admin, isbn, book_name, status, Issue_date) values('{}','{}','{}','{}','{}')".format(stu_admin, isbn_no, book_name, status, issue_date, )
    
    con=sqltor.connect (host="localhost", user="root", database="library")
    cursor=con.cursor()
    try:
        cursor.execute(issue_b)
        con.commit()
        print("Success")
    except:
        print("Error")
    
def return_book():
    
    stu_admin=input("Enter the Admin number of the student:")
    isbn_no=input("Enter ISBN number of the book which is to be returned:")
    status=input("Enter status to be updated:")
    return_date=input("Enter date of return:")
    return_b="update TRANSACTION_MASTER SET Return_date='{}' where admin='{}' and isbn='{}'".format(return_date, stu_admin, isbn_no)
    status_update="update TRANSACTION_MASTER SET status='{}'".format(status)
    
    con=sqltor.connect (host="localhost", user="root", database="library")
    cursor=con.cursor()
    cursor.execute(status_update)
    con.commit()
    try:
        cursor.execute(return_b)
        con.commit()
        print("Success")
    except:
        print("Error")
        
def view_bookstatus():
    
    isbn_no=input("Enter ISBN number of the book which is to be issued:")
    book_name=input("Enter Book Name:")
    view_status="Select * from TRANSACTION_MASTER where isbn='{}' and book_name='{}'".format(isbn_no, book_name)
    
    con=sqltor.connect (host="localhost",user="root", database="library")
    cursor=con.cursor()
    cursor.execute(view_status)
    data=cursor.fetchall()
    for row in data:
        print(row)
        
def issue_penalty():
    
    stu_admin=input("Enter the Admin number of the student:")
    isbn_no=input("Enter ISBN number of the book which is damaged:")
    penalty=input("Issue penalty:")
    ip="update TRANSACTION_MASTER SET Penalty='{}' where admin='{}' and isbn='{}'".format(penalty, stu_admin, isbn_no)
    
    con=sqltor.connect (host="localhost", user="root", database="library")
    cursor=con.cursor()
    try:
        cursor.execute(ip)
        con.commit()
        print("Success")
    except:
        print("Error")

#Stock

def add_stock():
    
    isbn_no=input("Enter ISBN number of the book:")
    stock=input("Enter the total number of books:")
    remaining=input("Enter the number of books in the library at the moment:")
    stock_add="insert into STOCK values('"+isbn_no+"','"+stock+"','"+remaining+"')"
    
    con=sqltor.connect (host="localhost", user="root", database="library")
    cursor=con.cursor()
    try:
        cursor.execute(stock_add)
        con.commit()
        print("Success")
    except:
        print("Error")
        
def view_stock():
    
    isbn_no=input("Enter ISBN number of the book:")
    stock_view="select * from STOCK where isbn_no='{}'".format(isbn_no)
    
    con=sqltor.connect (host="localhost",user="root", database="library")
    cursor=con.cursor()
    cursor.execute(stock_view)
    data=cursor.fetchall()
    for row in data:
        print(row)
        
def update_stock():
    
    isbn_no=input("Enter ISBN number of the book:")
    view_stock="select * from STOCK where isbn_no='{}'".format(isbn_no)
    
    con=sqltor.connect (host="localhost",user="root", database="library")
    cursor=con.cursor()
    cursor.execute(view_stock)
    data=cursor.fetchall()
    for row in data:
        print(row)
    
    def update_st():
        
        isbn_no=input("Enter ISBN number of the book:") 
        stock=input("Enter the total number of books:")
        update_stk="update STOCK SET stock={} where isbn_no={}".format(stock, isbn_no)
        
        con=sqltor.connect (host="localhost", user="root", database="library")
        cursor=con.cursor()
        try:
            cursor.execute(update_stk)
            con.commit()
            print("Success")
        except:
            print("Error")
        
    def update_rm():
        
        isbn_no=input("Enter ISBN number of the book:") 
        remaining=input("Enter the number of books in the library at the moment:")
        update_rem="update STOCK SET remaining={} where isbn_no={}".format(remaining, isbn_no)
        
        con=sqltor.connect (host="localhost", user="root", database="library")
        cursor=con.cursor()
        cursor.execute(update_rem)
        con.commit()
    
    print("Which stock detail would you like to update")
    print("1. Stock")
    print("2. Remaining")
    print("3. Back to menu")
    ch3=int(input("Enter your choice (1-3):"))
    if ch3==1:
        update_st()
    elif ch3==2:
        update_rm()
    elif ch3==3:
        main()
    else:
        print("Inavlid Choice!")
    
def delete_stock():
    
    isbn_no=input("Enter ISBN number of the book:")
    stock_delete="Delete from STOCK where ISBN_NO='{}'".format(isbn_no) 
    
    con=sqltor.connect (host="localhost",user="root", database="library")
    cursor=con.cursor()
    cursor.execute(stock_delete)
    con.commit()
    print("Rows affected:", cursor.rowcount)
    
def main():
    
    #mainprogram    
    print("WELCOME TO LIBRARY")
    print("1. ISBN")
    print("2. Manage Book Details")
    print("3. Manage Student Details")
    print("4. Book Transactions")
    print("5. Stock")
    ch=int(input("Enter you choice (1-5) :"))

    #ISBN
    if ch==1:
    
        print("1. Add ISBN Number")
        print("2. Search ISBN Number")
        print("3. Delete ISBN Number")
        print("4. Back to menu")
        char=int(input("Enter your choice (1-4):"))
    
        if char==1:
            isbninfo_add()
        elif char==2:
            isbninfo_search()
        elif char==3:
            isbninfo_delete()
        elif char==4:
            main()
        else:
            print("Invalid Choice!")
   
 #Book details
    if ch==2:
    
        print("1. Add Book Details")
        print("2. Search Book")
        print("3. Update Book Details")
        print("4. Delete Book Details")
        print("5. Back to menu")
        char1=int(input("Enter your choice (1-5):"))
    
        if char1==1:
            add_bookdetails()
        elif char1==2:
            search_bookdetails()
        elif char1==3:
            update_bookdetails()
        elif char1==4:
            delete_bookdetails()
        elif char1==5:
            main()
        else:
            print("Invalid Choice!")
        
    #Student Details        
    if ch==3:

        print("1. Add Student Details")
        print("2. Search Student")
        print("3. Update Student Details")
        print("4. Delete Student Details")
        print("5. Back to menu")
        char2=int(input("Enter your choice (1-5):"))
    
        if char2==1:
            add_studentdetails()
        elif char2==2:
            search_studentdetails()
        elif char2==3:
            update_studentdetails()
        elif char2==4:
            delete_studentdetails()
        elif char2==5:
            main()
        else:
            print("Invalid Choice!")
        
    #Book Transactions
    if ch==4:
    
        print("1. Issue Books")
        print("2. Return Books")
        print("3. View Book Status")
        print("4. Issue Penalty")
        print("5. Back to menu")
        char3=int(input("Enter your choice (1-5):"))
    
        if char3==1:
            issue_book()
        elif char3==2:
            return_book()
        elif char3==3:
            view_bookstatus()
        elif char3==4:
            issue_penalty()
        elif char3==5:
            main()
        else:
            print("Invalid Choice!")

    #Stock
    if ch==5:

        print("1. Add Stock")
        print("2. View Stock")
        print("3. Update Stock")
        print("4. Delete Stock")
        print("5. Back to menu")
        char4=int(input("Enter your choice (1-5):"))
    
        if char4==1:
            add_stock()
        elif char4==2:
            view_stock()
        elif char4==3:
            update_stock()
        elif char4==4:
            delete_stock()
        elif char4==5:
            main()
        else:
            print("Invalid Choice!")
main()

