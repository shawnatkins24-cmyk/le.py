import random
random.randint(10, 50)
x = [1,2,3,4,5,6,7]
random.shuffle(x)
print(x)

# sets 
fruits = {"berries", "passions", "berries", "mangoes", "berries"}
print(fruits)
# method CRUD
# adding items to the set
fruits.add("pawpaws")
print(fruits)
fruits_two = ["jack fruit", "apples", "oranges"]
fruits.update(fruits_two)
print(fruits)
# removing 
fruits.remove("apples")
print(fruits)
popped_returned = fruits.pop() # random item removed 
print(popped_returned, fruits)
fruits.discard("apples")
print(fruits)
fruits_copy = fruits.copy()
print(fruits_copy)

x = {1,2,3,4,5,6,7,8,9,10}
y = {2,5,6,10,15,22,7}
# difference
print(x.difference(y))
print(x.intersection(y))
print(x.union(y))
print(x.symmetric_difference(y))
# x.difference_update(y)
# anything that has update modifies the original set involved
x.isdisjoint(y) # what do we expect at this point
y.issuperset(x)
y.issubset(x)
x.clear()


print("1. Name")
print("2. Email")
print("3. DOB")
choice = input("choice 1-3: ")
if choice=="1":
   print("add name")
   while True:
       name = input("enter name")
       if name.lower() =='q':
           break
elif choice=="2":
     print("Email")
     while True:
         Email = input("enter Email")
           
elif choice=="3":
     print("DOB")
     while True:
         DOB = input("enter DD/MM/YEAR")
         
         
inventory = [
 {"name":"milk","qty":20,"price":2500}  
]

def update_stock():
    name = input("Enter product name:").strip().lower()

    for item in inventory:
        if item["name"].lower() == name:
            print(f"Current stock for {item['name']}:{item['qty']}")
            new_qty = input("Enter new quantity:")

            try:
                item["qty"]=int(new_qty)
                print(f"Updated! {item['name']}is now {item['qty']}units.")
            except ValueError:
                print("Please enter a valid number.")
                return
            
    print("Product not found")                
     

