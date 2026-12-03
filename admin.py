import sqlite3
import curd
import user
db = "database1"
con = sqlite3.connect(db)

cur = con.cursor()
'''cur.execute("create table if not exists admin(name text not null,email text primary key,password text not null)")
cur.execute("insert into admin values('Siddartha','siddu@gmail.com','1234')")
con.commit()'''


def admin_choice():
  print("   ...enter 1 for add new shoe...   ")
  print("   ...enter 2 for delete shoe...   ")
  print("   ...enter 3 for update shoe quantity...   ")
  print("   ...enter 4 for view all shoes...   ")
  print("   ...enter 5 for view all USERS...   ")
  print("   ...enter 6 for delete user...   \n")
  print("   ...enter 7 for delete all users...   \n")
  print("   ...enter 8 for quit...   \n")
  n = int(input("enter admin choice : "))
  while True:
    if n==1:
      curd.CRUD_create()
    if n==2:
      curd.CRUD_delete()
    if n==3:
      curd.CRUD_update_quantity()
    if n==4:
      curd.CRUD_read()
    if n == 5:
      user.get_all_users()
    if n == 6:
      user.delete_user()
    if n == 7:
      user.delete_all_users()
    if n==8:
      return
    n = int(input("enter admin choice : ")) 


def admin_verify():
  print("-----verify admin-----\n")
  email = input("enter email : ")
  password = input("enter password : ")
  cur.execute("select name from admin where email = ? and password = ?",(email,password))
  result = cur.fetchone()
  print(result)
  if result:
    admin_choice()
  else:
    return
