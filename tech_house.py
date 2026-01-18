import database as database
from datetime import datetime

class TechHouse:
    def __init__(self):
        database.init_database()
        self.cart = []

    def menu(self):
        while True:
            print("\nTech House online do'koniga xush kelibsiz!")
            print(
    """
    1. Mahsulotlarni ko'rish
    2. Mahsulotlarni qidirish   
    3. Savatcha
    4. Aksiyalar va a'zolik
    5. Qo'llab quvvatlash
    6. Admin panel
    0. Chiqish
""")
            selection = input("Menyudan birini tanlang: ")
            
            if selection == "1":
                self.view_categories()
            elif selection == "2":
                self.product_search()
            elif selection == "3":
                self.cart_view()
            elif selection == "4":
                self.discount()
            elif selection == "5":
                self.support()
            elif selection == "6":
                self.admin_panel()
            elif selection == "0":
                print("Dasturdan chiqish")
                break
            else:
                print("Xato. Noto'g'ri tanlov")
            

    def view_categories(self):
        categories = [
    "Oshxona texnikasi",
    "Tozalash uskunalari",
    "Isitish va sovutish qurilmalari",
    "Shaxsiy parvarish qurilmalari",
    "Aqlli uy texnikasi"
]


        while True:
            print("\nKategoriya:")
                    
            for i, category in enumerate(categories, 1):
                print(f"{i}. {category}")
            print("0. Orqaga")
            choice = input("\nKategoriya tanlang: ")

            if choice == "0":
                break
                
            category_index = int(choice) - 1
            if 0 <= category_index < len(categories):
                self.product_menu(categories[category_index])
            else:
                input("Noto'g'ri. Davom etish uchun Enter ni bosing...")
                break

    def product_menu(self, category):
        products = database.products_by_category(category)

        while True:
            print(f"\nKategoriya: {category}")
            print(f"{'ID':<5} {'Nomi':<20} {'Narxi':<15} {'Mavjudligi':<15}")

            for product in products:
                print(f"{product['id']:<5} {product['name']:<20} {product['price']:<15} {product['status']:<15}")

            print("\n1. Savatchaga qo'shish")
            print("0. Orqaga")

            selection = input("\nTanlang: ")
            if selection == "0":
                break
            elif selection == "1":
                product_id = input("ID raqamini kiriting: ")
                self.add_product_cart(product_id)
            else:
                input("Xato orqaga qaytish uchun Enter ni bosing...")


    def product_search(self):
        query = input("\nQidirayotdan mahsulotingizni yozing: ")
        result = database.search_product(query)
        if not result:
            print("Mahsulot topilmadi!")
            return
        
        print(f"Qidiruv natijasi: ('{query}')")
        for product in result:
            print(f"ID: {product['id']}| Nomi: {product['name']}| Narxi: {product['price']} so'm| Mavjudligi: {product['status']}| Kategoriya: {product['category']}")

        selection = input("\nSavatchaga qo'shasizmi? (ha/yo'q): ")

        if selection.lower() == "ha":
            product_id = input("\nID raqamini kiriting: ")
            self.add_product_cart(product_id)

    def add_product_cart(self, product_id):
        product = database.product_by_id(product_id)

        if product:
            self.cart.append(product)
            print(f"{product['name']} savatchaga qo'shildi.")
            input("Davom etish uchun Enter ni bosing...")
        else  :
            print("Noto'g'ri ID raqami.")
            
    def cart_view(self):
        if not self.cart:
            print("Savatchangiz bo'sh!")
            return
        total = 0
        print("\nSavatchangizdagi mahsulotlar:")
        
        for product in self.cart:print(f"ID: {product['id']} | Nomi: {product['name']} | Narxi: {product['price']} so'm | Mavjudligi: {product['status']}")                    
        total += product["price"]
        print(f"\nJami narx: {total} so'm")
        print("1. Buyurtma berish")
        print("2. Savatchani bo'shatish")
        print("0. Orqaga")
        
        selection = input("Tanlang: ")
        if selection == '1':
            self.buyurtma_berish(total)
        elif selection == '2':
            self.cart = []
            input("Savatcha tozalandi. Davom etish uchun Enter ni bosing...")

    def buyurtma_berish(self, total):
        print("Buyurtmani rasmiylashtirish")

        name = input("Ismingizni kiriting: ")
        phone = input("Telefon raqamingizni kiriting: ")
        address = input("Manzilingizni kiriting: ")

        print("Yetkazib berish usuli:")
        print("1. Uyga yetkazib berish")
        print("2. Do'kondan olib ketish")

        yetkazib_berish_turi = input("Yetkazib berish turini tanlang (1/2): ")
        if yetkazib_berish_turi == "1":
            print("Uyga yetkazib berish.")
        elif yetkazib_berish_turi == "2":
            print("Do'kondan olib ketish.")
            print("A'zolik paketingiz bormi? ")

            print("1. Bronza (5% chegirma)")
            print("2. Sliver (10% chegirma)")
            print("3. Gold (15% chegirma)")
            print("4. Biznes paket (20% chegirma)")
            print("5. Yo'q")

            choose_membership = input("A'zolik paketini tanlang 1 dan 5 gacha: ")
            dicount = 0
            membership = "Oddiy"
            if choose_membership == "1":
                dicount = 0.05
                membership = "Bronza"
            elif choose_membership == "2":
                dicount = 0.10
                membership = "Sliver"
            elif choose_membership == "3":
                dicount = 0.15
                membership = "Gold"
            elif choose_membership == "4":
                dicount = 0.20
                membership = "Biznes paket"

            total_price = total * (1 - dicount)
            points = 0
            if membership == "Bronza":
                points = total_price * 0.02
            elif membership == "Sliver":
                points = total_price * 0.05
            elif membership == "Gold":
                points = total_price * 0.10
            elif membership == "Biznes paket":
                points = total_price * 0.15
            print(f"Buyurtmangiz qabul qilindi! Jami to'lov: {total_price} so'm")
            print("\n")

            print(f"Mijoz: {name}")
            print(f"Telefon raqam: {phone}")
            print(f"Manzil: {address}")
            print(f"A'zolik paketi: {membership}")
            print(f"Chegirma: {total * dicount} so'm")
            print(f"To'lov summasi: {total_price} so'm")
            print(f"Ballaringiz: {points} ball")

            tasdiqlash = input("Buyurtmani tasdiqlaysizmi? (ha/yo'q): ")
            
            if tasdiqlash.lower() == "ha":
                print("\n========= TECH HOUSE CHEK =========")
                for p in self.cart:
                    print(f"{p['name']}  -  {p['price']} so'm")
                    
                    print("----------------------------------")
                    print(f"Jami: {total_price} so'm")
                    print(f"A'zolik: {membership}")
                    print(f"Chegirma: {total * dicount} so'm")
                    print("==================================")

                    customer_id = database.add_customer(name, phone, address, membership, points)

                    date_now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                    for product in self.cart:
                        database.add_sale(customer_id, product["name"], date_now)

                    self.cart = []
                    input("Buyurtma muvaffaqiyatli qabul qilindi! Enter ni bosing...")

            else:
                print("Buyurtma bekor qilindi")

    def discount(self):
        print(f"A'zolik paketi")
        print(f"1. Bronza - oddiy ballar, 5% chegirma")
        print(f"2. Silver - ko'proq ballar, 10% chegirma")
        print(f"3. Gold - bepul ballar, 15% chegirma, yuqori ball")
        print(f"4. Biznes paket - ulgurji xaridlar va maxsus chegirmalar")
        print(f"\nAksiyalar:")
        print(f"Ramazon oyi munosabai bilan 50% chegirma")
        input("f\n Orqaga Enter bosing")

    def support(self): 
        print(f"Qo'llab quvvatlash: ")
        print(f"Telefon: +998 87 020 70 62")
        print(f"Email: madinaxontoxirjonovna@gmail.com")
        print(f"Telegram bot: @tech_house_bot")
        print(f"Ish vaqti: 08:00 - 20:00")
        print(f"Orqaga Enter bosing")

    def admin_panel(self):
        password = input("Admin parolini kiriting: ")
        if password != "admin123":
            input("Parol noto'g'ri, iltimos qaytadan urinib ko'ring. Enterni bosing")
            return


        while True:
            print(f"Admin panel:")
            print(f"1. Mahsulot qo'shish")
            print(f"2. Sotuv tarixini ko'rish")
            print(f"3. Mijozlar ro'yxatini ko'rish")

            selection = input("Tanlang: ")
            if selection == "0":
                break
            if selection == "1":
                name = input("Nomi: ")
                price = int(input("Narxi: "))
                category = input("Kategoriya: ")
                database.add_product(name, price, category)
                print("Mahsulot qo'shildi")
            elif selection == "2":
                sales = database.sales
                print(f"\n Sotuvlar tarixi: ")
                for i in sales:
                    print(f"ID: {i['id']} | Mijoz ID: {i['customer_id']} | Mahsulot nomi: {i['product_name']} | Sana: {i['date']}")
                    input("Orqaga Enterni bosing")
            elif selection == "3":  
                customers = database.customers
                print(f"\n Mijozlar ro'yxati: ")
                print(f"{'ID':<4} {'Nomi': <20} {'Azolik':<12} {'Ballar':<10} {'Xaridlar'}")

                for i in customers:
                    payments = database.customer_payment(i['id'])
                    item = " , ".join(payments) if payments else "Xaridlar yo'q"
                    print(f"{i['id']:<4} {i['name']:<20} {i['membership']:<12} {i['points']:<10} {item}")
                input("Orqaga Enterni bosing")