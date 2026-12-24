#!/usr/bin/env python
# coding: utf-8

# In[ ]:


#Day 3 Python Operator


# In[1]:


#arthematic operation with example
a = 20
b = 10
print ( a + b)
print (a - b)
print (a * b)
print (a / b)
print (a // b)
print (a ** b)
print ( a % b)


# In[2]:


# What is the difference between / and //? 
# / gives normal division.
#   // gives floor division.
print (10 / 3)
print ( 10 // 3)


# In[3]:


#Comparison operators
#These operators compare two values.
a = 10
b = 20
print( a == b)
print(a != b)
print(a > b)
print ( a < b )
print ( a >= b)
print (a <= b)


# In[2]:


# and both must be true
is_prime = True
bill = 600
print(is_prime and bill > 499) # True and True=True
# or - Any OnE True is enough
print(bill > 1000 or is_prime) # False or True = True
#not - oppsite
print (not is_prime) #False


# In[4]:


#if - elif - else - Decision MakingThis is the brain of every app - Zomato, Swiggy, Ola all run on this.
#Colon : + Indentation (4 spaces) is compulsory. No indent = error.
bill = 600
if bill > 499:
   print ("Free Delivery")
elif bill >=299:
   print("Delivery : 30 Rs")
else:
   print("Delivery:50 Rs")


# In[15]:


#Real-Time Scenario: Zomato Delivery Logic
#Day 3 Zomato - Operators + if else
bill = float(input("Enter Bill Amount:"))
is_prime = input("Are you prime?: Yes/No") == "Yes"
print(f"Bill: {bill} | Prime:{is_prime}")
if bill >= 499 and is_prime:
    print("Free Delivery + 10% Discount - Prime Offer!")
elif bill >= 499:
    print("Free Delivery")
elif bill >= 299:
    print("Delivery Charge: 30 Rs")
else:
    print("Delivery Charge: 50 Rs")


# In[26]:


#Task 1 - Student Pass / Fail + Grade
# Take marks as int input
marks = int(input("Enter the marks:"))
if marks > 90:
    print(f"Grade A- Excellent| marks:{marks} ")
elif marks > 75:
    print(f"Grade B | marks:{marks}  ")
elif marks >= 50:
    print(f"Grade C - Pass  | marks:{marks}  ")
else:
    print(f"Fail- Need to pratice | marks:{marks} ")



# In[29]:


#Task 2 - The Trap Task
#What will this print? Think before running:
age = 35
print (age == 35) # ?
print (age = 35) # what happens here and why?
#First works because its == is true and age = 35  it will store the value


# In[60]:


# Break 3 - Extra Real-Time Scenarios - Do Any 3
# Scenario 1 - Ola Surge Pricing
distance_km = float(input("Enter the distance in km:"))
is_peak_hour = input( "Enter is peak_hour:yes/no") == "yes"
print(f"Distance: {distance_km} | Peak Hour: {is_peak_hour}")
#If distance_km > 10 and is_peak_hour -> Fare = distance _ 20 (Surge) Print fare with round(fare, 2)
if distance_km > 10 and is_peak_hour:
    fare = distance_km * 20
else:
    fare = distance_km * 15

print(f"fare with round:" ,  fare)



# In[65]:


#Now Login Scenario - You Said You Didn't UnderstandLogin is the SAME pattern, 
#just with == instead of >.Think of it like your phone lock:
username = input("Enter the user name:")
password = input("Enter the password:")
print(f"you typed  UserName: {username} | Password:{password}")
if (username == "roshan" and password == "python@123"):
   print ("Login Success - Welcome Roshan")
else:
   print("Login Failed- Wrong UserName and Password")


# In[76]:


"""
Scenario 2 - Amazon - Discount Logic
Take bill (float)
If bill >= 2000 -> 20% discount
Elif bill >= 1000 -> 10% discount
Else -> No discount
Calculate final = bill - discount and print.
"""
bill = float(input("Enter bill Amount:"))
if bill > 2000:
    discount = bill * 0.20
elif bill >= 1000:
    discount = bill * 0.10
else: 
    discount = 0
final =  bill - discount
print(f"Bill: {bill} | Discount: {round(discount, 2)} | Final to Pay: {round(final, 2)}")


# In[85]:


#Movie Ticket - Age Check
age = int(input("Enter Age:"))
if age < 5:
    price = 0
    print("Free Entry-Baby Ticket")
elif age <18:
     price = 100
     print("Half Ticket")
else:
    price = 200
    print("Full Ticket")
print(f"Age:{age} | Ticket Price:{price}")


# In[88]:


#Day more
basic_salary = 25000
hra = 5000
travel = 2000
deductions = 3000
total_salary = basic_salary + hra + travel
net_salary = total_salary - deductions
annual_net_salary = net_salary * 12
average_daily_net_salary = net_salary / 30
print (f"Total Salary befor deduction:{total_salary}")
print (f"Net Salary post deductions:{net_salary}")
print (f"Annual Salary post deductions:{annual_net_salary}")
print(f"Average Daily net salary:{average_daily_net_salary}")
annual_basic_salary = basic_salary * 12
annual_deductions = deductions * 12
print(f"annual basic salary:{annual_basic_salary}")
print(f"annual deduction:{annual_deductions}")


# In[ ]:




