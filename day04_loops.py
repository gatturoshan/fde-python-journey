#!/usr/bin/env python
# coding: utf-8

# In[3]:


# for loop = Do same work for each item
for i in range(5):
    print (i)


# In[5]:


#1 to 10, jump 2
for i in range(1,11,2):
    print(i)


# In[6]:


#10 to 1 reverse
for i in range(10,0,-1):
    print(i)


# In[7]:


#Loop over List - Real DE Work:
# This is exactly how DE processes data
bills = [600,150,350,1200,80]
for bill in bills:
    if bill > 499:
        print(f"Bill {bill} - Free Delivery")
    else:
        print(f"Bill {bill} - Delivery Charges 50 Rs")


# In[8]:


#lopp over string
for letter in "Roshan":
    print(letter)


# In[11]:


# Day 4 - For Loop Basics
print("--- 1 to 10 ---")
for i in range(1,11):
    print(i)
print("--- Even Number's 2 to 20 ---")
for i in range(2,21,2):
    print(i)
print("--- Table of 5 ---")
for i in range(1,11):
    print(f"5 x {i} = {5 * i}")


# In[12]:


# Main Task - Do This - Billing Loop
# Main Task - Gattu Agencies - Total Sales
bills = [600,150,350,1200,80,499,900]
total = 0
free_delivery_count = 0
for bill in bills:
    total = total + bill #add each bill in total
    if bill > 499:
        free_delivery_count = free_delivery_count + 1
        print(f"Bill:{bill} - Free Delivery")
    else:
        print(f"Bill: {bill} - Delivery 50 Rs")
print(f"Total Sales:{total}")
print(f"Free Delivery Orders: {free_delivery_count}")
print(f"Total Orders: {len(bills)}")


# In[15]:


#Task 2 - The Interview Task   What will this print? Think before running:
total = 0
for i in range(1,6):
    total = total + i
    print(total) #inside the loop that's why it print iterate and loop till 5 completes 
print(total) # outside the loop it not show all iterate values it shows directly 15 post doing the iterate


# In[16]:


#while Loop - Loop Till Condition True
# while loop - Like OTP retry, Login retry
attempt = 1
while attempt <= 3:
    print(f"Attempt made: {attempt} - Trying to login")
    attempt = attempt + 1  # VERY IMPORTANT - Without this, infinite loop! If you forget attempt = attempt + 1, 
    #loop never stops. Your laptop will hang. Always increase counter in while.
print("3 Attempt over")



# In[21]:


# While - Login Retry - Real App Logic
password = ""
attempt = 0
while password != "python123" and attempt < 3:
    password = input("Enter the password:")
    attempt = attempt + 1
    if password == 'python123':
        print("Login sucussfully")
    else:
        print(f"Wrong Password - {3 - attempt} tries left")
if password != 'python123':
    print("Account is locked - To may retries")


# In[24]:


#break and continue - Interview Favourite:
# break = Stop loop fully
for i in range(1,11):
    if i == 5:
        break; #stop at 5
    print(i)
# Output: 1,2,3,4





# In[25]:


# continue = Skip this one, go to next
for i in range(1,11):
    if i == 5:
        continue # Skip 5
    print(i)


# In[36]:


#Extra Real-Time Scenarios - Do Any 3
#Take bills list, for each bill print Free Delivery or Paid. Same as Break 2, but with your own 5 bills.
bills = [250, 600, 499, 1200, 350]
free_delivery_min = 500
for bill in bills:
    if bill >= free_delivery_min:
        print(f"total:{total} -  Free Delivery")
else:
    print(f"Bill:{bill} - Delivery 50 Rs")


# In[39]:


# Find sum of even numbers 1 to 20
total = 0
for i in range(1,21):
    if i % 2 == 0:
        total = total + 1
print(f"Sum of Even: {total}")


# In[65]:


#Scenario 3 - Multiplication Table - User Input
#Take num as int input, print its table 1 to 10 using for.
num = int(input("Enter to view multiplication table from 1 to 10 using"))
for i in range(1,11):
    print(f"{num} x {i} = {num * i}") 


# In[67]:


#Scenario 4 - Count Prime Orders - While + Input
#Ask user for bill amounts till they type 0 to stop:
total = 0
bill = float(input("Enter Bill (0 to stop):"))
while bill != 0:
    total = total + bill
    bill = float(input("Enter Bill (0 to stop):"))
print(f"Total Sales: {total}")


# In[71]:


#Scenario 5 - Star Pattern - Fun But Interview Asks It
for i in range(0,6):
    print("*" * i)


# In[4]:


#for loop to print 1 to 10
for i in range(1,11):
    print(i)
#for loop to print table of 7
num = 7
for i in range(1,11):
   print(f"{num} x {i} = {num * i}") 
#while loop to print 1 to 5
num = 1 
while num <= 5:
      print(f"{num}")
      num = num + 1
print("5 Attempt over")





# In[ ]:




