import json
with open("DB.json","r") as f:
   users= json.load(f)
'''
print(users)
new_user = {
    "id": 4,
    "name": "Priya Patel",
    "age": 24,
    "city": "Mumbai"
}
users.append(new_user)
print(users)
with open("DB.json","w") as f:
   json.dump(users,f,indent=4) 

for user in users:
   print(user["name"])
   '''