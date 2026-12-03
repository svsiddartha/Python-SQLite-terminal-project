import sqlite3
import admin
import user

print("   ...enter USER for shopping...   ")
print("   ...enter ADMIN for modify...   ")
print("   ...enter EXIT for exit...   \n")

n = input("enter choice : ")
while True:
  if n.lower()=="user":
    user.user_verify()
  if n.lower()=="admin":
    admin.admin_verify()
  if n.lower()=="exit":
    break
  n = input("enter choice : ") 