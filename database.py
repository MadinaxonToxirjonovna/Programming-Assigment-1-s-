product = [
    {"id": 1,
     "name": "Sovutkich ",
     "price": 15_999_000,
     "status": "Mavjud",
     "category": "Oshxona texnikasi"
     },
    {"id": 2,
     "name": "Qahva mashinasi",
     "price": 4_799_000,
     "status": "Mavjud",
     "category": "Oshxona texnikasi"
     },
    {"id": 3,
     "name": "Kir yuvish mashinasi",
     "price": 3_616_000,
     "status": "Mavjud",
     "category": "Tozalash uskunalri"
     },
    {"id": 4,
     "name": "Konvektor",
     "price": 555_000,
     "status": "Mavjud",
     "category": "Isitish va sovutish qurilmalari"
     },
    {"id": 5,
     "name": "Fen",
     "price": 449_000,
     "status": "Mavjud emas",
     "category": "Shaxsiy parvarish qurilmalari"
     },
    {"id": 6,
     "name": "Konvektor",
     "price": 418_800,
     "status": "Mavjud",
     "category": "Aqilli uy texnikasi"
     },
    {"id": 7,
     "name": "Oppo A6 Pro",
     "price": 4_399_000,
     "status": "Mavjud",
     "category": "Aqqli uy texnikasi"
     },
    {"id": 8,
     "name": "Changyitkich",
     "price": 699_000,
     "status": "Mavjud emas",
     "category": "Tozalash uskunalri"
     },
    {"id": 9,
     "name": "Konditsioner",
     "price": 3_490_000,
     "status": "Mavjud",
     "category": "Isitish va sovutish qurilmalari"
     }
]

def init_database():
    pass


customers = []    

sales = []

def search_product(sorov):
    return [i for i in product if sorov.lower() in i["name"].lower()]


def product_by_id(product_id):
    for p in product:
        if int(p["id"]) == int(product_id):
            return p
    return None

def products_by_category(category):
    return [i for i in product if i["category"] == category]

def add_product(name, price, category):
    new_id = len(product) + 1
    new_product = {
        "id": new_id,
        "name": name,
        "price": price,
        "status": "Mavjud",
        "category": category
    }
    product.append(new_product)
    return new_id



def add_customer(name, email, address, membership, points):
    new_id = len(customers) + 1
    new_customer = {
        "id": new_id,
        "name": name,
        "email": email,
        "address": address,
        "membership": membership,
        "points": points
    }
    customers.append(new_customer)
    return new_id

def add_sale(customer_id, product_name, date):
    new_id = len(sales) + 1
    new_sale = {
        "id": new_id,
        "customer_id": customer_id,
        "product_name": product_name,
        'date': date
    }
    sales.append(new_sale)

def update_product(product_id, status):
    for i in product:
        if int(i['id']) == int(product_id):
            i['status'] = status
            return True
    return False
def customer_payment(customer_id):
    return [i['product_name'] for i in sales if i['customer_id'] == customer_id]

