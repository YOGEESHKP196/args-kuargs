register = {
    "name":"yogee",
    "age":32,
    "accept_terms":True
}
print(register)
print(register["name"])
print(register.get("name"))
print(register.keys())
print(register.values())
register.pop("age")
print(register)