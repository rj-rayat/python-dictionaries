person = {
    "name": "Rayat",
    "age":25,
    "weight":53,
    "isBright":True,
    "skills":["Programmer", "Writer", "Book"]
}

person.pop("skills")

print(person)

person.popitem()
print(person)