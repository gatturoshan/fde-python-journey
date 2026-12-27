# 1. Nested Dictionary = Dictionary inside a dictionary
# Real API data looks like this
#Example 1:
student = {
    "name" : "Roshan",
    "skill" : {
        "python" : "Intermediate",
        "git" : "Beginner"
                }
}
print (student["skill"]["python"])

# 2. List of Dictionaries = Many records
# This is how real time store users, products, employees:

mobiles = [
    {
        "brand" : "Samsung",
        "price" : 20000,
    },
    { "brand" : "Apple",
      "price" : 50000,  
    },
    {
        "brand" : "Xiaomi",
        "price" : 15000,
    }
]
for mobile in mobiles:
    print(mobile["brand"],mobile["price"])

# Print only names of employees with salary > 50000
# Print total salary of all employees

employees = [
    {"name" : "Ravi",
     "salary" : 40000,
     "department" : "IT"
     },
     {"name" : "Sneha",
      "salary" : 60000,
      "department" : "Finance"
      },
     {"name" : "Swapna",
      "salary" : 70000,
      "department" : "HR"
      }
     
]
total = 0
highest = employees[0]
for employee in employees:
    total = total + employee["salary"] # or total += employee["salary"]
    
    if employee["salary"] > highest["salary"]:
        highest = employee
    if employee["department"] == "IT":
        print(f"IT Employee:{employee['name']}")
average = total / len(employees)
print(f"Hightest Paid Employee:{highest['name']}") 
print(f"Total Salary:{total}")
print(f"Average Salary:{average}")


# interview question:
"""
1. Nested Dictionary = Dictionary inside a dictionary
One record, with sub-information inside.python
student = {"name": "Roshan", "skills": {"python": "intermediate"}}
# access: student["skills"]["python"]
2. List of Dictionaries = List of many records
Many employees, many products, many users.pythonemployees = [
    {"name": "Ravi", "salary": 40000},
    {"name": "Sneha", "salary": 60000}
]
#access: employees[0]["name"]  -> Ravi
Your employees code today is list of dictionaries, not nested.
"""

"""
--- I have question what is difference between list,dictionary and nested ---
This confusion is normal, and interviewers test exactly this.
Think of real life:
1. List = Queue of items
Only values, accessed by position number starting from 0. 
fruits = ["apple", "banana", "mango"]
print(fruits[0])  # apple
print(fruits[1])  # banana
Use when: you only have a collection of similar items, no labels needed.
2. Dictionary = One record with labels 
Key-value pairs, accessed by key name.
employee = {"name": "Ravi", "salary": 40000, "department": "IT"}
print(employee["name"])    # Ravi
print(employee["salary"])  # 40000 Use when: one person / one product with details.
3. Nested Dictionary = Dictionary inside dictionary
One record, but one value itself has sub-details. 
employee = {
    "name": "Ravi",
    "address": {"city": "Hyderabad", "pincode": 500001}
}
print(employee["address"]["city"])  # HyderabadRead left to right: employee → address → city
Use when: details inside details. API data is mostly like this.
4. List of Dictionaries = Many records
This is what you coded today. Not nested, it's a list containing many dictionaries.
employees = [
    {"name": "Ravi", "salary": 40000},
    {"name": "Sneha", "salary": 60000}
]
print(employees[0]["name"])  # Ravi
print(employees[1]["name"])  # Sneha
First [0] picks record from list, then ["name"] picks key from dictionary.
Use when: many employees / products / users.
Type  Accessby Example
List Index number fruits[0]
Dictionary Key   employee["name"]
NestedDictionary Key,then key employee["address"]["city"]
List of Dictionaries Index, then key employees[0]["name"]
Interviewer check for you:
In employees[1]["salary"], what does [1] do, 
and what does ["salary"] do?
Answer in your words.
"""

"""
Interview Questions for RevisionT
ry to say these answers out loud once:
Q1. What is a dictionary?
A dictionary stores data in key-value pairs.
Q2. List vs dictionary?
A list accesses data using an index starting from 0. A dictionary accesses data using a key.
Q3. Why use .get()?
We use .get() to avoid a KeyError if the key is missing. It returns None or a default value.You also learned an important lesson today: Python runs top to bottom, so print after update, not before.
"""