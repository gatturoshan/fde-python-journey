me = {
    "name": "Roshan",
    "age": 21,
    "goal": "FDE",
    "python_day": 7
}
me ["city"] = "Bangalore"
me["python_day"] = 8
print(me["name"])
print(me["goal"])
print(me["python_day"])
print(me)
# key value combination is called item interview question
# for key, value in dict.items():
for key,value in me.items():
    print(key, ":", value)

#Interview version:A list accesses data using an index, 
# which starts from 0. A dictionary accesses data using a key.
# We use .get() to avoid a KeyError if the key is missing. It returns None or a default value.
print(me.get("salary"))
print(me.get("salary", "Not Found"))

#Task 1
mobile = { "brand":"Samsung",
          "price" : 20000,
          "color" : "Black",
          "ram" : "16GB"}
mobile["color"] = "dark blue"
mobile["price"] = 25000
print(mobile)
print(mobile.get("color"))
print(mobile.get("price"))

for key, value in mobile.items():
    print(key, ":", value)