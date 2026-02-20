# # # # # # # # # # # # # #  number=int(input('enter your value'))
# # # # # # # # # # # # # # # # # # # if age>=18:
# # # # # # # # # # # # # # # # # # #     print("eligible for vote")
# # # # # # # # # # # # # # # # # # # else:
# # # # # # # # # # # # # # # # # # #     print("go and sleep")
# # # # # # # # # # # # # # # # # # if number==1:
# # # # # # # # # # # # # # # # # #     print("for kannada")
# # # # # # # # # # # # # # # # # # elif number==2:
# # # # # # # # # # # # # # # # # #     print("for english")
# # # # # # # # # # # # # # # # # # else:
# # # # # # # # # # # # # # # # # #     print("yes its me")
# # # # # # # # # # # # # # # # # # for i in range(5,23):
# # # # # # # # # # # # # # # # #     # print(i)
# # # # # # # # # # # # # # # # #
# # # # # # # # # # # # # # # # # list=['abhi','uday','kunda']
# # # # # # # # # # # # # # # # # for i in     list:
# # # # # # # # # # # # # # # # # #     print('order is delivered to',i)
# # # # # # # # # # # # # # # # # list_salary=[70000,50000,30000,80000]
# # # # # # # # # # # # # # # # # for i in list_salary:
# # # # # # # # # # # # # # # # #     print(2*i)
# # # # # # # # # # # # # # # # # A=int(input("enter the value:"))
# # # # # # # # # # # # # # # # # B=int(input("enter the value:"))
# # # # # # # # # # # # # # # # # if A >= B :
# # # # # # # # # # # # # # # # #     print("yes")
# # # # # # # # # # # # # # # # # else:
# # # # # # # # # # # # # # # # #     print("no")
# # # # # # # # # # # # # # # # # eligible_for_discount=2000
# # # # # # # # # # # # # # # # # p_amount=float(input("enter the value:"))
# # # # # # # # # # # # # # # # # if p_amount >= eligible_for_discount:
# # # # # # # # # # # # # # # # #     discount = 0.1 * p_amount
# # # # # # # # # # # # # # # # #     final_amount = p_amount - discount
# # # # # # # # # # # # # # # # #     print("congrats you got 10% discount:",discount)
# # # # # # # # # # # # # # # # #     print("and your final amount is :",final_amount)
# # # # # # # # # # # # # # # # # else:
# # # # # # # # # # # # # # # # # #     print("sorry")
# # # # # # # # # # # # # # # # # NI=int(input("enter the number of items:"))
# # # # # # # # # # # # # # # # # item_threshold=5
# # # # # # # # # # # # # # # # # if NI >= item_threshold:
# # # # # # # # # # # # # # # # #     vochur=1500
# # # # # # # # # # # # # # # # #     print("congrats,\n you are elible for vochur of amount:",vochur)
# # # # # # # # # # # # # # # # # else:
# # # # # # # # # # # # # # # # #     print("\nbuy some more item to get vochur")
# # # # # # # # # # # # # # # # print("/nhumiditu:low , temperature:high")
# # # # # # # # # # # # # # # # humidity=input("enter humidity:")
# # # # # # # # # # # # # # # # temperature=input("enter teperature:")
# # # # # # # # # # # # # # # # if humidity=="low" and temperature=="low":
# # # # # # # # # # # # # # # #     print("it is a hot desert")
# # # # # # # # # # # # # # # # elif     humidity=="low" and temperature=="high":
# # # # # # # # # # # # # # # #     print("it is tropical forest")
# # # # # # # # # # # # # # # # elif  humidity=="high" and temperature=="low":
# # # # # # # # # # # # # # # #     print("it is an artic desert")
# # # # # # # # # # # # # # # # else:
# # # # # # # # # # # # # # # #     print("yes we are in bengaluru")
# # # # # # # # # # # # # # # wood = input("enter the kind of wood:")
# # # # # # # # # # # # # # # total_ton = int(input("enter the total ton:"))
# # # # # # # # # # # # # # # rate_perton = 8000
# # # # # # # # # # # # # # # per_kg = 100
# # # # # # # # # # # # # # #
# # # # # # # # # # # # # # # if wood=="teak wood" and total_ton>=0:
# # # # # # # # # # # # # # #     final_amount =  rate_perton * total_ton
# # # # # # # # # # # # # # # elif wood == "pine wood" and total_ton>=0:
# # # # # # # # # # # # # # #     final_amount = rate_perton  * total_ton
# # # # # # # # # # # # # # # else:
# # # # # # # # # # # # # # #     weight = int(input("enter the weight in kg :"))
# # # # # # # # # # # # # # #     final_amount = (rate_perton * total_ton ) + (weight * per_kg)
# # # # # # # # # # # # # # # print("the kind of wood is",wood, "and rate is",final_amount )
# # # # # # # # # # # # # from os import times
# # # # # # # # # # # # #
# # # # # # # # # # # # # # b = "anhsxa"
# # # # # # # # # # # # # # print(b.title())
# # # # # # # # # # # # # indian_city= ["Banglore","Mandya","Kowdle"]
# # # # # # # # # # # # # print("\nour service in india ",indian_city)
# # # # # # # # # # # # # destination = (input("\nenter the destination:").title())
# # # # # # # # # # # # # domastic_amount = 100
# # # # # # # # # # # # #
# # # # # # # # # # # # # if destination in indian_city:
# # # # # # # # # # # # #     shipping_cost = domastic_amount
# # # # # # # # # # # # #     print("shipping amount for",destination,"is:rs",shipping_cost)
# # # # # # # # # # # # # # else:
# # # # # # # # # # # # # #     print("Sorry, we do not ship to", destination)
# # # # # # # # # # # # # a = ("venkateshwara")
# # # # # # # # # # # # # # for me in a:
# # # # # # # # # # # # # #     if me=="t":
# # # # # # # # # # # # # #         continue
# # # # # # # # # # # # # #     print(me)
# # # # # # # # # # # # for x in range (5,100,5):
# # # # # # # # # # # #     print("the value of x is :
# # # # # # # # # # # from typing import final
# # # # # # # # # # #
# # # # # # # # # # # #
# # # # # # # # # # # # i = 1
# # # # # # # # # # # # while  i < 8:
# # # # # # # # # # # #     if i == 5:
# # # # # # # # # # # #         i=i+1
# # # # # # # # # # # #         continue
# # # # # # # # # # # #     print(i)
# # # # # # # # # # # #     i = i + 1
# # # # # # # # # # # #
# # # # # # # # # # # # # else:
# # # # # # # # # # # # #     print("meet me")
# # # # # # # # # # # books = {
# # # # # # # # # # #          "etl testing" :200,
# # # # # # # # # # #          "hadoop testing":300,
# # # # # # # # # # #          "python testing":400,
# # # # # # # # # # #          "automation testing":500
# # # # # # # # # # # }
# # # # # # # # # # # for book, price in books.items():
# # # # # # # # # # #     print(f"book {book} price of : Rs {price}")
# # # # # # # # # # # total_cost = 0
# # # # # # # # # # # discount_percentage =10
# # # # # # # # # # # shopping_cart= []
# # # # # # # # # # # while True:
# # # # # # # # # # #     selected_book = input("\nwhich book you want to purchase (or) Type 'done': ").lower()
# # # # # # # # # # #     if selected_book =='done':
# # # # # # # # # # #         break
# # # # # # # # # # #     if selected_book in books:
# # # # # # # # # # #         total_cost = total_cost + books[selected_book]
# # # # # # # # # # #         shopping_cart.append(selected_book)
# # # # # # # # # # #         print(f"{selected_book.title()} added to the shopping cart:")
# # # # # # # # # # #     else:
# # # # # # # # # # #         print(f"book {selected_book.title()} not found in store.")
# # # # # # # # # # # if len(shopping_cart) == 1:
# # # # # # # # # # #     print(f"\nyou choose book '{shopping_cart[0].title()}' is available and the price is:{ total_cost} ")
# # # # # # # # # # # if  len(shopping_cart) > 2:
# # # # # # # # # # #     discount =  total_cost * discount_percentage / 100
# # # # # # # # # # #     final_cost = total_cost - discount
# # # # # # # # # # #     print(f"\nyour actual order price  is :Rs .{total_cost}")
# # # # # # # # # # #     print(f"\nyour discount value is: Rs. {discount}")
# # # # # # # # # # #     print(f"\n total cost after getting discount is : Rs.{final_cost}")
# # # # # # # # # # # else:
# # # # # # # # # # #     print("thanks for shopping")
# # # # # # # # # #
# # # # # # # # # # inventory = {}
# # # # # # # # # # while True:
# # # # # # # # # #     item_name = input("\nenter the item name (or) type stop to exit: ").title()
# # # # # # # # # #     if item_name.lower() == 'stop':
# # # # # # # # # #         break
# # # # # # # # # #     qty = input("enter the quantity:")
# # # # # # # # # #     if not qty.isdigit():
# # # # # # # # # #         print("invalid input, please enter valid qty!")
# # # # # # # # # #         continue
# # # # # # # # # #     #updating inventory
# # # # # # # # # #     quantity = int(qty)
# # # # # # # # # #     if item_name in inventory:
# # # # # # # # # #         inventory[item_name] = inventory[item_name] + quantity
# # # # # # # # # #     else:
# # # # # # # # # #         inventory[item_name] = quantity
# # # # # # # # # #     print("\ninventory:")
# # # # # # # # # #     for item, qt in inventory.items():
# # # # # # # # # #        print(f"{item}:{qt}"
# # # # # # # # from fileinput import close
# # # # #   #ASSIGNMENT OF IF AND ILIF AND ELSE BLOCK
# # # # # # # # # order_price = int(input("enter the order price Rs:"))
# # # # # # # # # if order_price >= 10000:
# # # # # # # # #     discount = order_price * 0.1
# # # # # # # # #     print("your discounted price is :Rs ", discount)
# # # # # # # # # elif   8000 <= order_price  < 10000:
# # # # # # # # #      discount = order_price * .08
# # # # # # # # #      print("your discounted price is :Rs ", discount)
# # # # # # # # # elif   5000 <= order_price <8000:
# # # # # # # # #      discount = order_price * .05
# # # # # # # # #      print("your discounted price is :Rs ", discount)
# # # # # # # # # elif 3000 <=  order_price <5000:
# # # # # # # # #     discount = order_price * 0.03
# # # # # # # # #     print("your discounted price is :Rs ", discount)
# # # # # # # # # elif order_price > 3000 :
# # # # # # # # #    discount = ''"C:\Users\DELL\Documents"
# # # # # # # # #    print("your discounted price is :Rs ", discount)
# # # # # # # # # final_price = orderprice - discount
# # # # # # # # # print("your ordered price is : Rs ", order_price)
# # # # # # # # # print("the final price after the discount is :",final_price)
# # # # # # # # # print("Thank you for visiting our store .we look forword to visit to see you again")
# # # # # # # #
# # # # # # # # #FILE HANDLING PROGRAMS9
# # # # # # # #
# # # # # # # f = open("C:/Users/DELL/Documents/ansible-full-commands.txt", "r")
# # # # # # # print(f.read())
# # # # # # # f.close()
# # # # # # # print("\nthe product data displayed")
# # # # # # f = open("E:/python_files/demo.txt",'w')
# # # # # # f.write("pid pname place\n")
# # # # # # f.write('abhi,native,mandya\n')
# # # # # # f.write('amma,native,koudle\n')
# # # # # # f.write('uday,native,sattegala')
# # # # # # f.close()
# # # # # # f1 = open("E:/python_files/demo.txt",'r')
# # # # # # print(f1.read())
# # # # # # f.close()
# # # # # # print("value inserted")
# # # # #
# # # # #
# # # # # experience = int(input("enter the year of experience you have:"))
# # # # # name = input("enter the name")
# # # # # if experience >= 10:
# # # # #     employee_salary=100000
# # # # #     employee_category = "senior_employee"
# # # # # elif 5<= experience < 10 :
# # # # #     employee_salary = 150000
# # # # #     employee_category = "senior associate"
# # # # # elif 2<= experience < 5:
# # # # #     employee_salary = 50000
# # # # #     employee_category = "junior-level_emp"
# # # # # else:
# # # # #     employee_salary = 30000
# # # # #     employee_category = "fresher"
# # # # # print("Mr.",name ,"welcome to nsr technology\n "
# # # # #       "And your monthly salary is ",employee_salary,"And your designation is :",employee_catego
# # # # def abhishek(name):
# # # #     print(f"hi shede    {name} :")
# # # # abhishek("uday")
# # # def abhi(name = "abhishek"):
# # #     print(f"my name is {name}")
# # #
# # # abhi("raju")
# # # abhi()
# # #
# # #
# # #
# # def abhi(a,b,c,d):
# #     return a+b*c-d
# # result = abhi(1,3,5,7)
# # print(f"the result is:{result} ")
# # def abhi(Fname , Lname):
# #     print(Fname+ "   " +Lname)
# # abhi("me", "abhi")
# # def abhi(a,b):
# #     c = a + b
# #     return print(c)
# # abhi(3,3)
#
# def abhi():
#     pass
#
# def abhi(*cources):
#     print("the cource is :",cources[2])
#
# def abhi(mandya,nagendra,uday):
#     print("the designation of mandya and uday is : :",mandya ,"and ",uday)
# abhi(mandya="tester",uday="aws  devops engineer",nagendra="developer")
#
#
# rude = {"c":"aaa",
#     "v":"qdqd",
#     "q":"3edvs"}
# def abhi(rude):
#     for x in rude:
#         print(f"the value of {x}  is :{rude[x]}")
#
# abhi(rude)
from tkinter.font import names
from unittest.mock import inplace

# category =input("enter product category :").title()
# ord_amount =int(input("enter the amount"))
#
# def dis_cal(category , ord_amount ):
#     if category == "books":
#         dis_amount_per = 0.1
#     elif category == "electronics":
#         dis_amount_per = 0.15
#     elif category == "clothing":
#         dis_amount_per = 0.2
#
# dis_amount_per = dis_cal(category, ord_amount)
# disc_amount =   ord_amount * dis_amount_per
# final_amount = ord_amount - disc_amount
# print(f"the final amount is :{final_amount}")
# class car:
#     model ="abhi"
#     rate = 1000000000000000000000000000000000000000
# #classes
#
# obj =car()
# print(obj.model,obj.rate)
#
#
# class student():
#     id = 222
#     name = "abhi"
#     branch = "civil"
#     print(id)
#     def student_detalis(self):
#          id = 322
#          name = "raj"
#          print("student id is :",id)
#          print("student name is :", name)
#
#     def nsr(self):
#          course = "python"
#          duraton = 3
#          print("course is :",course)
#          print("duration is :",duraton)
#
# obj=student()
# obj.student_detalis()
# obj.nsr()
# print("the id number of student is",obj.id,"of name",obj.name,"and the branch is ",obj.branch)
#
# n = int(input("enter the value of n:"))
# for i in range(1,16):
#     if i % 3 == 0 and i % 5 == 0:
#         print("FIZZBUZZ")
#     elif i % 3 == 0:
#         print("FIZZ")
#     elif i % 5 == 0:
#         print("BUZZ")
#     else:
#         print(i)
print('hello world,i am abhi')

































