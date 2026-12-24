#!/usr/bin/env python
# coding: utf-8

# In[2]:


#Day 1 seller profile creator realtime secaniro
# This is how the data stored in DB by the DE
sellar_name = "Gattu Agencies"
city = "Hyderabad"
store_age = 16
is_verified = True
rating = 4.6
print ("Sellar Name:",sellar_name)
print ("Store Located At:",city)
print ("Store Since:",store_age)
print ("Is Store Valid:",is_verified)
print ("Customer rating for store:",rating)
# One line out which used and stored by DE
print ( f"Sellar Name: {sellar_name} | Store Located At: {city} | Store Since: {store_age} | Is Store Valid: {is_verified} | Customer rating for store: {rating}")


# In[3]:


#Task1 Print statement by storing variable
course_name = 'Python'
course_fee = 9999.50
course_duration = 7
is_enrolled = True
print (f"Course Name: {course_name} | Course Fee: {course_fee} | Course Duration: {course_duration} | Enrolled: {is_enrolled}")


# In[4]:


#Task2 Real Time DE
sellar_profile = 'Roshan'
city_name = 'Hyderabad'
store_age = 16
goal = "Data Engineer"
print (f" sellar_profile: {sellar_profile} | city_name: {city_name} | store_age:{store_age} | goal:{goal}")


# In[4]:


#Task 3 - Fix The Bug:
# 1course = "Python"  # Why fails?
# my-course = "Python" # Why fails?
# if = "Python" # Why fails? - if is keyword
course = "Python"
my_course = "Python" 
my_if = 'python'
print(course,my_course,my_if)


# In[14]:


# Task 4 Python Keywords
#print all python keywords 
import keyword
print(keyword.kwlist)


# In[15]:


#Task 5 Challenge : create 3 variables and swap values.
a = 10
b = 20
a,b=b,a
print (a,b)


# In[8]:


#Task 5 realtime
# Task to create the user booking a movie ticket
movie_name="Pushpa 2"
theatre_name="PVR Hyderabad"
seats=2
ticket_price=350.50
is_confirmed= True
print(f"Movie: {movie_name},Theatre: {theatre_name},Seats:{seats},Price:{ticket_price},Confirmed:{is_confirmed}")


# In[10]:


#Task 5 Secanrio 2
# Gym Membership
member_name = 'Roshan'
plan_type = 6
duration_in_month= 'months'
monthly_fee = 2000
member_active = True
print(f"MemberName:{member_name},PlanType:{plan_type},Duration:{duration_in_month},Fee:{monthly_fee},ActiveMember:{member_active}")
print ("MemberName:",member_name)
print ("PlanType:",plan_type)
print ("Duration:",duration_in_month)
print ("Fee Charged Monthly:",monthly_fee)
print("ActiveMember:",member_active)


# In[21]:


#Task Secanrio 3
#Patient Details 
patient_firstname = 'Roshan'
patient_lastname = 'Jameer'
age= 35
blood_group = 'B'
weight = 95.5
has_diabeties = False
print (f"Patient_FirstName:{patient_firstname} | Patient_LastName:{patient_lastname} | Patient_Age:{age} | BloodGroup:{blood_group} | Weight:{weight} | IsPatientDiabiteis:{has_diabeties}")
print ("PatientName:",patient_firstname , patient_lastname)
print ("Patient Age:", age)
print ("PatientWeight:", weight)
print ("Patient Blood Group:",blood_group)
print ("PatientDiabetiesStatus:",has_diabeties)
print ("age:",type(age))
print ("Weight:",type(weight))


# In[24]:


#Task 5 Secnario Bank Account HDFC/SBI swap branch
account_holder = 'Roshan Jameer'
account_number = 1000129029102
balance = 12930.23
brancha = 'HDFC'
branchb = 'SBI'
print ("Branch Name:", brancha,branchb)
brancha,branchb = branchb , brancha
print("Branch Name:",brancha, branchb)



# In[31]:


citya ='Hyderabad'
temp1 = 28.2
humidity1 ='65%'
condition1 = 'sunny'
raining1 = False
print (f"{citya},{temp1},{humidity1},{condition1},{raining1}")
cityb ='Banglore'
temp1 = 24.0
print (f"{cityb},{temp1}")


# In[34]:


# student-name = "Roshan"
# class = "Python"
_price = 100
# total marks = 90


# In[37]:


# Try 1 - This will FAIL
#2city = "Hyderabad"

# Try 2 - This will PASS
city2 = "Hyderabad"
print(city2)

# Try 3 - This is COMMENT, will PASS because Python ignores it
# 2city = "Hyderabad"
print("Comment line ignored, no error")


# In[ ]:




