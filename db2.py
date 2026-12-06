import pymysql
connection_obj = pymysql.connect(
    host = "localhost",
    user = "root",
    password = "root",
    database = "Customer_db",
    port = 3307
)
print(connection_obj)

cursor_obj = connection_obj.cursor()
# print(cursor_obj)

# cursor_obj.execute("show databases")

# for i in cursor_obj:
#     print(i)

# cursor_obj.execute("create database Customer_db")
# print("Database created")


# cursor_obj.execute("create table Customer_db.details(Cust_id int,Name varchar(30),Age int(5),Gender varchar(10),Email varchar(50),phone_No varchar(15),DOB date,Address varchar(255),city varchar(50))")
# print("Table created")

qry = "insert into details(Cust_id, Name, Age, Gender, Email, Phone_No, DOB, Address, City) values(%s,%s,%s,%s,%s,%s,%s,%s,%s)"

vals = [
    (1,"Lion",23,"Female","Lion@123.gmail.com",'9845098450','2000-8-7','MG road','Haveri'),
    (2,"Chaitra",24,"Female",'chaitra@gmail.com', '9876543210', '2003-05-15', 'MG Road', 'Haveri'),
    (3,"Bhoomika",25,"Female",'bhomi@gmail.com','9876543211', '2001-03-10', 'BTM Layout', 'Bangalore'),
    (4,"Veda",18,"Female",'veda@gmail.com', '9876543214', '2004-09-05', 'Rajaji Nagar', 'Bangalore'),
    (5,"Shaila",40,"Female",'shai@gmail.com', '9876543216', '2003-02-18', 'Market Road', 'Haveri'),
    (6,"Shekappa",50,"Male",'shekappa@gmail.com', '9876543218', '2001-12-14', 'Station Road', 'Belgaum'),
    (7, 'Chaitra', 22, 'Female', 'chaitra@gmail.com', '9876543210', '2003-05-15', 'MG Road', 'Haveri'),

    (8, 'Rahul', 24, 'Male', 'rahul@gmail.com', '9876543211', '2001-03-10', 'BTM Layout', 'Bangalore'),

    (9, 'Priya', 23, 'Female', 'priya@gmail.com', '9876543212', '2002-07-20', 'Gandhi Nagar', 'Hubli'),

    (10, 'Arun', 25, 'Male', 'arun@gmail.com', '9876543213', '2000-01-12', 'Jayanagar', 'Mysore'),

    (11, 'Sneha', 21, 'Female', 'sneha@gmail.com', '9876543214', '2004-09-05', 'Rajaji Nagar', 'Bangalore'),

    (12, 'Kiran', 26, 'Male', 'kiran@gmail.com', '9876543215', '1999-11-25', 'Vidya Nagar', 'Dharwad'),

    (13, 'Pooja', 22, 'Female', 'pooja@gmail.com', '9876543216', '2003-02-18', 'Market Road', 'Haveri'),

    (14, 'Vijay', 27, 'Male', 'vijay@gmail.com', '9876543217', '1998-06-30', 'Whitefield', 'Bangalore'),

    (15, 'Anjali', 24, 'Female', 'anjali@gmail.com', '9876543218', '2001-12-14', 'Station Road', 'Belgaum'),

    (16, 'Suresh', 28, 'Male', 'suresh@gmail.com', '9876543219', '1997-04-22', 'Main Road', 'Haveri')
]

cursor_obj.executemany(qry,vals)
connection_obj.commit()
print( cursor_obj.rowcount,"rows got inserted ")


cursor_obj.close()
connection_obj.close()