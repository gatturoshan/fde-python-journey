#!/usr/bin/env python
# coding: utf-8

# In[1]:


#Trap input return alway str
price = input("Enter the Price") # user type 500
print (type(price)) # <class str not int
print (price + price)


# In[3]:


price = int(input("Enter the price"))
print (type(price))
print (price + price)


# In[24]:


# Day 2 Real Time Secenario Swiggy  order billing tool
# Data Type + input ()
product_name =  input("Enter the product name:")
price = float(input("Enter the price:"))
quantity = int(input("Enter the Quantity:"))
total =  price * quantity
print(f"ProductName:",{product_name})
print(f"Price of the Product:",{price})
print(f"Quantity:",{quantity})
print(f"Total Bill:",{total})
print("Type of product:",type(product_name)) #str
print("Type of price:",type(price)) #float
print("Type of quantity:",type(quantity)) #int
#List + Dic very important for DE/SE
skills = ["Python","SQL","Pandas","Gen AI"]
profile = {"name":"Roshan","experience":16,"goal":"Data Engineer"}
print(skills)
print(profile)


# In[10]:


#Day2 Task1 Student Marks Calculator
student_name = 'Roshan'
marks1 = 90
marks2 = 90
marks3 = 90 
total = marks1 + marks2 + marks3
average = total/3
print (f"Student Name:{student_name} | Total: {total} | average:{average}")
print(type(student_name))
print(type(marks1))
print(type(marks2))
print(type(marks3))
print(type(total))
print(type(average))


# In[12]:


# Day2 Task2 Trap
a = input("Enter First Number:") # Enter 10
b = input("Enter Second Number:") # Enter 20
print (a + b) # what will print ? 1020 or 30 ? why ?
#Fix the above as it gives result 1020 due the print function only print value to the screen 
# as it not convert to int instead the input values takes it as string
a = int(input("Enter First Number:")) # Enter 10
b = int(input("Enter Second Number:")) # Enter 20
print (a + b)


# In[14]:


#Day3 Break-3 Extral real time
#Secenario 1 Flipka
#Take input: product, price (float), quantity (int)
#Calculate total + delivery 50. Print final bill.
#Example: Laptop 50000 x 1 + 50 = 50050rt
product = input('Enter the Product Name')
price = float(input('Enter the price'))
quantity = int(input('Enter the quantity to purchase'))
delivery = 50
final_bill = price * quantity + delivery
print(f"Product Purchased: {product} | Total Bill: {final_bill}")


# In[16]:


#Scenario 2 - Ola / Uber Fare
#Take input: distance_km (float), rate_per_km (float)
#Calculate fare = distance_km _ rate_per_km
#Print: Distance: 12.5 km | Fare: 187.5
distance_km = float(input('Enter distance to travel'))
rate_per_km = float(input('Enter rate per kilo meter distance'))
fare = distance_km * rate_per_km
print(f"Distance travelled: {distance_km} | rate_per_km:{rate_per_km} | distance covered:{distance_km} | Total Fare:{fare}")


# In[18]:


#Scenario 3 - Movie Ticket With GST
#Take input: tickets (int), price_per_ticket (float)
#Calculate: total = tickets _ price, gst = total * 0.18, final = total + gst
#Print final amount.
tickets = int(input('Enter to book the count:'))
price_per_ticket = float(input('Enter the price per ticket:'))
total = tickets * price_per_ticket
gst = total * 0.18
final_bill = total + gst
print(f"Each Ticket:{price_per_ticket} | Ticket Purchased:{tickets} | Amount to be paid:{final_bill} | GST:{gst} | '*Note:Gst included in the bill'")


# In[ ]:


#Scenario 4 - List + Dict Challenge
tools = ["Python","SQL","Pandas"]
user = {"name":"Roshan","city":"Hyderabad"}
print(tools)
print(user)
print(user["name"]) # how to get values from dic very important for API data


# In[22]:


#Scenario 5 - None - Missing Data
#In Data Engineering, if data is missing, it comes as None.
phone_number = None
print(phone_number)
print(phone_number is None) # True means no data found
print(type(phone_number)) # class type


# In[ ]:




