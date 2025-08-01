"""
Task 6: Electronics Store Nested Cart
Three friends, Tobi, Lami, and Chinedu, visit an electronics store together. 
They decide to share **one big smart cart** that can group items by the department they are picked from.
The cart keeps track of each department with the items selected inside it.

cart = {
    "phones": {},
    "laptops": {},
    "accessories": {}
}

Each product in the store is represented as a tuple: (product_name, price) because these details never change.

During shopping:
- Tobi picks up an iPhone for 750000 Naira in the "phones" department.
- Lami adds a Dell XPS Laptop for 1200000 Naira in the "laptops" department.
- Chinedu adds Wireless Earbuds for 50000 Naira in the "accessories" department.
- Tobi changes his mind and removes the iPhone from the cart.
- Lami then adds another accessory: a Gaming Mouse for 35000 Naira
"""
cart = {"phones": {},"laptops": {},"accessories": {} }
Tobi= Lami= Chinedu= cart
Tobi["phones"]["iphone"]=750000
print(Tobi)
Lami["laptops"]["Dell XPS"]=1200000
print(Lami)
Chinedu["accessories"]["Wireless"]=5000
print(Chinedu)
Tobi["phones"].pop("iphone")
print(Tobi)
Lami["accessories"]["Gaming mouse"]=3500
print(Lami)

snapshot = cart.copy()
print(snapshot)
print(hex(id(Tobi)))
print(hex(id(Lami)))
print(hex(id(Chinedu)))
print(hex(id(snapshot)))
print(hex(id(cart)))
cart.clear()
print(cart)
print(Tobi,Lami,Chinedu)
