import sqlite3
from tabulate import tabulate
db = "database1.db"
con = sqlite3.connect(db)
cur = con.cursor()
def create_table():
  cur.execute("create table if not exists shoestore(id INTEGER PRIMARY KEY AUTOINCREMENT,brand text not null,type text not null,gender text not null,availble bool not null,price real not null,quantity int)")

  print("table created")


#-------------CREATE-----------------

def CRUD_create():
  brand = input("enter shoe brand : ")
  type = input("enter shoe type : ")
  gender = input("enter shoe gender : ")
  availble = bool(input("enter shoe availble : "))
  price = float(input("enter shoe price : "))
  quantity = int(input("enter shoe quantity : "))

  sql = '''insert into shoestore(brand,type,gender,availble,price,quantity)
    values(?,?,?,?,?,?);'''
  values = (brand,type,gender,availble,price,quantity)
  cur.execute(sql,values)
  con.commit()
  if cur.rowcount > 0:
    print("data inserted")
  else:
    print("data not inserted")


#--------------READ-----------------

def CRUD_read():
  cur.execute("select * from shoestore")
  result = cur.fetchall()
  headers = [col[0] for col in cur.description]
  print(tabulate(result,headers=headers,tablefmt="github"))

#-------------UPDATE-----------------

def CRUD_update_quantity():
  id = int(input("enter id : "))
  quantity = int(input("enter new quantity : "))
  sql = "update shoestore set quantity = ? where id = ? if exists"
  cur.execute(sql,(quantity,id))
  con.commit()
  if cur.rowcount>0:
    print("row updated")
  else:
    print('row not updated')


#-------------DELETE-----------------

def CRUD_delete():
  id = int(input("enter id : "))
  sql = "delete from shoestore where id = ?"
  cur.execute(sql,(id,))
  con.commit()
  if cur.rowcount>0:
      print("row updated")
  else:
      print('row not updated')


#-----------USER OPERATIONS-------------

def USER_buy():
  id = input("enter shoe id : ")
  cur.execute("update shoestore set quantity = quantity-1 where id = ?",(id,))
  con.commit()
  cur.execute("select availble from shoestore where id = ?",(id,))
  res = cur.fetchone()
  result3, = res 
  if result3 == 1:
    cur.execute("select brand,gender,type,price from shoestore where id = ?",(id,))
    res2 = cur.fetchall()
    header = ["brand","gender","model","price"]
    print(tabulate(res2,headers=header,tablefmt="grid"))
  else:
    print("product is out of stock..!")
    

