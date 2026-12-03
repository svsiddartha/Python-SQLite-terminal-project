import sqlite3
import curd
from tabulate import tabulate
con = sqlite3.connect("database1.db")
cur = con.cursor()
cur.execute("create table if not exists users(id INTEGER PRIMARY KEY AUTOINCREMENT,name text not null,phone text not null,email text)")


def user_choice():
  print("")
  print("   ...enter 1 for view all shoes...   ")
  print("   ...enter 2 for buy shoe...   ")
  print("   ...enter 3 for quit...   \n")
  n = int(input("enter user choice : "))
  while True:
    if n==1:
      curd.CRUD_read()
    if n==2:
      curd.USER_buy()
    if n==3:
      return
    n = int(input("enter user choice : ")) 

def user_verify():
  print("-----------welcome user-------------")
  name = input("enter your name : ")
  phone = input("enter your phone number : ")
  email = input("enter your email (OPTIONAL) : ")
  cur.execute("insert into users(name,phone,email) values(?,?,?)",(name,phone,email))
  con.commit()
  if cur.rowcount > 0:
    user_choice()
  else:
    print("failed to enter...!")
    return


def get_all_users():
  cur.execute("select * from users")
  result = cur.fetchall()
  headers1 = [col[0] for col in cur.description]
  print(tabulate(result,headers=headers1,tablefmt="fancy_grid"))

def delete_user():
  id = int(input("enter user's id : "))
  cur.execute("delete from users where id = ?",(id,))
  con.commit()
  if cur.rowcount > 0:
    print("user deleted successfully")
  else:
    print("deletion failed..!")

def delete_all_users():
  cur.execute("delete from users")
  con.commit()
  print("all users details deleted")