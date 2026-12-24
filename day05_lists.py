#!/usr/bin/env python
# coding: utf-8

# In[26]:


#Topic: List + Loop + If - Together = Real App
bill = [600,150,1200,80,499]
print (bill[0],"First") #First
print (bill[1]) #second in list
print (bill[2]) #Third
print (bill[3]) #Fourth
print (bill[4]) #Fivth
#print (bill[5]) #sixth
bill.append(900)
print(bill)
print(bill[-1])
bill.insert(0,202)
print(bill)
sum(bill)
print(bill)
print(max(bill))
print(sum(bill))
print(min(bill))
print(len(bill)) #count
print(bill[0])
print(bill[-1])


# In[31]:


#1 pattern in DE / DS interviews. Learn this by heart.Task: From bills list, 
#find:Total Sales --> How many Free Delivery orders (bill >= 499)
#Total of ONLY Free Delivery orders  --> Make a NEW list of only big bills
# Main Task Gattu Agenecies - filter + sum
bills = [600,150,1200,80,499,900,350,250]
total = 0
free_count = 0
free_total = 0
big_bills = [] #empty list to collect the bill bills
for bill in bills:
    total = total + bill # 1. Add to total always 
    if bill >= 499:
        free_count = free_count + 1 # 2. count free orders +1=count
        free_total = free_total + bill # 3. Add to free total - +bill = Sum
        big_bills.append(bill)  # 4. Add to new list
    else: 
        print(f"Bills {bill} - pay 50 Rs Delivery")
        print(f"Total Sales: {total}")
        print(f"Free Delivery Orders:{free_count}")
        print(f"Free Delivery Total: {free_total}")
        print(f"Big Bills List: {big_bills}")
        print(f"Total Orders: {len(bills)}")


# In[38]:


#Nested Loop - Loop Inside Loop  One loop inside another. Like: 
#For each city, for each customer. Real example: 2 days, each day 3 bills
# Nested Loop - 2 Days Sales
# Day 1 bills: [100, 200, 300]
# Day 2 bills: [400, 500, 600]
all_days = [[100,200,300], [400,500,600]]
for day in all_days:
    print(f"New Day Started")
    for bill in day:
        print(f"Bill: {bill}")


# In[41]:


#Break 3 Code - Multiplication Tables 1 to 3:
for num in range(1,4):
    print(f"------Table of {num}-----")
    for i in range (1,6):
        print(f"{num} x {i} = {num * i}")


# In[43]:


#Break 3 - Extra Scenarios - Do Any 3Scenario 1 - Find Even Bills Only
bills = {600,151,300,1201,80}
for bill in bills:
    if bill % 2 == 0:
        print(f"{bill} - Even")


# In[45]:


#Scenario 2 - Discount List
#Take bills, make new list final_bills where if bill >= 1000, 10% off, else same price.
bills = {1200,500,2000,300}
final_bills = []
for bill in bills:
    if bill >= 1000:
        final_bills.append(bill * 0.90)
    else:
        final_bills.append(bill)
print(final_bills)


# In[51]:


#Scenario 3 - User Input List - Till 0
#Ask bills till user types 0, store in list, then print total + max.
bills =[]
bill = float(input("Enter the Bill (0 to stop):"))
while bill != 0:
    bills.append(bill)
    bill = float(input("Enter the Bill (0 to stop):"))
print(f"Bills:{bill}")
print(f"Total: {sum(bills)}")
print(f"Max Bill:{max(bills)}")
print(f"count:{len(bills)}")


# In[52]:


#Scenario 4 - Count Pass / Fail
marks = [95,45,78,30,88,62]
pass_count =0 
fail_count = 0
for m in marks:
    if m > 50:
        pass_count = pass_count + 1
    else:
        fail_count =fail_count + 1
print(f"Pass: {pass_count} | Fail:{fail_count}")




# In[ ]:




