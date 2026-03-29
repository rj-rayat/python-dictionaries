person = {
    "name": "Rayat",
    "age":25,
    "weight":53,
    "isBright":True,
    "skills":["Programmer", "Writer", "Book"]
}


name = person["name"]
print(name)

age = person.get("age")
print(age)

keys = person.keys()
print(keys)

person["iq"] = "All"

print(keys)

values = person.values()
print(values)