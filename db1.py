import pymysql

# # #creating a connection obj
con_obj= pymysql.connect(user="root",password="root",host="localhost",database="CAR")
# print(con_obj) 

# # #creating a cursor obj
cur_obj=con_obj.cursor()
# print(cur_obj)

# #  # creating all the databases present in mysql
# # cur_obj.execute("show databases")
# # for i in cur_obj:
#  #   print(i)


# # #creating a new database
# cur_obj.execute("create database CAR")
# print("database created")



#creating a new table in database
# cur_obj.execute("create table car_info(Brand varchar(20),model varchar(20),price int(7),colour varchar(20))")
# print("Table created")


# cur_obj.execute("insert into car_info(Brand,model,price,colour)values('BMW','M5',2000000,'black')")
# con_obj.commit()
# print("Data inserted")

# qry='insert into car_info(Brand,model,price,colour) values()'

import pymysql

# # #creating a connection obj
con_obj= pymysql.connect(user="root",password="root",host="localhost",database="CAR")
# print(con_obj) 

# # #creating a cursor obj
cur_obj=con_obj.cursor()
# print(cur_obj)

# #  # creating all the databases present in mysql
# # cur_obj.execute("show databases")
# # for i in cur_obj:
#  #   print(i)


# # #creating a new database
# cur_obj.execute("create database CAR")
# print("database created")



#creating a new table in database
# cur_obj.execute("create table car_info(Brand varchar(20),model varchar(20),price int(7),colour varchar(20))")
# print("Table created")


# cur_obj.execute("insert into car_info(Brand,model,price,colour)values('BMW','M5',2000000,'black')")
# con_obj.commit()
# print("Data inserted")

qry='insert into car_info(Brand,model,price,colour) values()'

import pymysql

# # #creating a connection obj
con_obj= pymysql.connect(user="root",password="root",host="localhost",database="CAR")
# print(con_obj) 

# # #creating a cursor obj
cur_obj=con_obj.cursor()
# print(cur_obj)

# #  # creating all the databases present in mysql
# # cur_obj.execute("show databases")
# # for i in cur_obj:
#  #   print(i)


# # #creating a new database
# cur_obj.execute("create database CAR")
# print("database created")



#creating a new table in database
# cur_obj.execute("create table car_info(Brand varchar(20),model varchar(20),price int(7),colour varchar(20))")
# print("Table created")


# cur_obj.execute("insert into car_info(Brand,model,price,colour)values('BMW','M5',2000000,'black')")
# con_obj.commit()
# print("Data inserted")

# qry='insert into car_info(Brand,model,price,colour) values()'

# cur_obj.close()
# con_obj.close()