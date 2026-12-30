import tkinter as tk
from tkinter import messagebox
import json
import uuid
import csv
from datetime import datetime
import hashlib

# BRAND COLOURS
NAVY = "#101B35"
GOLD = "#C6A568"
WHITE = "#FFFFFF"

# MAIN APPLICATION WINDOW

root = tk.Tk()

root.title("Chiqa's Pizzeria")
root.geometry("800x600")
root.resizable(False, False)

root.configure(bg="#101B35")




pizza_menu = {
    "Margherita": {
        "small": 3500,
        "medium": 4500,
        "large": 6000
    },

    "Pepperoni": {
        "small": 3500,
        "medium": 4500,
        "large": 6000
    },

    "BBQ Chicken": {
        "small": 4000,
        "medium": 5000,
        "large": 6000
    },

    "Hawaiian": {
        "small": 3500,
        "medium": 4500,
        "large": 6000
    },

    "Meat lovers": {
        "small": 3500,
        "medium": 4500,
        "large": 6000
    },

    "Chicken suya": {
        "small": 3500,
        "medium": 4500,
        "large": 6000
    },

    "Veggie supreme": {
        "small": 3500,
        "medium": 4500,
        "large": 6000
    },

    "Supreme (All dressed)": {
        "small": 3500,
        "medium": 4500,
        "large": 6000
    },

    "Peri-Peri Chicken": {
        "small": 3500,
        "medium": 4500,
        "large": 6000
    },

    "Four Cheese (Quattro Formaggi)": {
        "small": 3500,
        "medium": 4500,
        "large": 6000
    },

    "Chicken Alfredo": {
        "small": 3500,
        "medium": 4500,
        "large": 6000
    },

    "Beef Suya / Spicy Beef": {
        "small": 3500,
        "medium": 4500,
        "large": 6000
    }
}


# AVAILABLE TOPPINGS

toppings = {
    "Cheeses": [
        "Mozzarella",
        "Cheddar",
        "Parmesan",
        "Gorgonzola",
        "Feta"
    ],

    "Meats & Poultry": [
        "Pepperoni",
        "Grilled Chicken",
        "Chicken Suya",
        "Peri-Peri Chicken",
        "Beef",
        "Beef Suya",
        "Bacon",
        "Sausage"
    ],

    "Vegetables": [
        "Jalapenos",
        "Red Onions",
        "Bell Peppers",
        "Mushrooms",
        "Black Olives",
        "Diced Tomatoes",
        "Pineapple",
        "Spinach"
    ],

    "Herbs, Spices & Oils": [
        "Fresh Basil",
        "Fresh Cilantro",
        "Chili Flakes",
        "Olive Oil"
    ]
}


# TOPPING PRICES

topping_prices = {
    "Mozzarella": 500,
    "Cheddar": 500,
    "Parmesan": 700,
    "Gorgonzola": 1000,
    "Feta": 700,

    "Pepperoni": 800,
    "Grilled Chicken": 1000,
    "Chicken Suya": 1000,
    "Peri-Peri Chicken": 1000,
    "Beef": 800,
    "Beef Suya": 1000,
    "Bacon": 1000,
    "Sausage": 700,

    "Jalapenos": 300,
    "Red Onions": 200,
    "Bell Peppers": 300,
    "Mushrooms": 400,
    "Black Olives": 400,
    "Diced Tomatoes": 200,
    "Pineapple": 300,
    "Spinach": 300,

    "Fresh Basil": 300,
    "Fresh Cilantro": 300,
    "Chili Flakes": 200,
    "Olive Oil": 300
}

cart = []

customers = {}


def register_customer(first_name, last_name, email, phone, password):

    first_name = first_name.strip()
    last_name = last_name.strip()
    email = email.strip().lower()
    phone = phone.strip()

    if not first_name or not last_name or not email or not phone or not password:
        messagebox.showerror("Registration Error", "Please fill in all fields.")
        return

    if email in customers:
        messagebox.showerror(
            "Registration Error",
            "An account with this email already exists."
        )
        return

    hashed_password = hashlib.sha256(
        password.encode()
    ).hexdigest()

    customers[email] = {
        "first_name": first_name,
        "last_name": last_name,
        "phone": phone,
        "password": hashed_password
    }

    save_customers()

    messagebox.showinfo(
        "Success",
        "Your account has been created successfully!"
    )

    show_login_screen()



def login_customer(email, password):

    email = email.strip().lower()

    if email not in customers:
        messagebox.showerror(
            "Login Failed",
            "No account found with this email address."
        )
        return

    hashed_password = hashlib.sha256(
        password.encode()
    ).hexdigest()

    if customers[email]["password"] != hashed_password:
        messagebox.showerror(
            "Login Failed",
            "Incorrect password. Please try again."
        )
        return

    messagebox.showinfo(
        "Login Successful",
        "Welcome back, " + customers[email]["first_name"] + "!"
    )

    show_customer_dashboard(email)



def load_customers():

    global customers

    try:
        with open("customers.json", "r") as file:
            customers = json.load(file)

    except FileNotFoundError:
        customers = {}



def save_customers():

    with open("customers.json", "w") as file:
        json.dump(customers, file, indent=4)


# CLEAR CURRENT SCREEN

def clear_screen():
    for widget in root.winfo_children():
        widget.destroy()


# WELCOME SCREEN

def show_welcome_screen():

    clear_screen()
    title = tk.Label(
        root,
        text="CHIQA'S PIZZERIA",
        font=("Georgia", 30, "bold"),
        bg=NAVY,
        fg=GOLD
    )
    title.pack(pady=(80, 15))
    subtitle = tk.Label(
        root,
        text="Fresh Pizza. Made Your Way.",
        font=("Georgia", 13, "italic"),
        bg=NAVY,
        fg=WHITE
    )
    subtitle.pack(pady=10)
    subtitle.pack(pady=10)

    tk.Button(
        root,
        text="Create Account",
        font=("Arial", 14),
        width=20,
        command=show_registration_screen
    ).pack(pady=15)

    tk.Button(
        root,
        text="Create Account",
        font=("Arial", 14, "bold"),
        width=20,
        bg=GOLD,
        fg=NAVY,
        activebackground="#D8B879",
        activeforeground=NAVY,
        relief="flat",
        cursor="hand2",
        command=show_registration_screen
    ).pack(pady=15)

    tk.Button(
        root,
        text="Login",
        font=("Arial", 14, "bold"),
        width=20,
        bg=GOLD,
        fg=NAVY,
        activebackground="#D8B879",
        activeforeground=NAVY,
        relief="flat",
        cursor="hand2",
        command=show_login_screen
    ).pack(pady=10)

    tk.Button(
        root,
        text="Exit",
        font=("Arial", 14, "bold"),
        width=20,
        bg=GOLD,
        fg=NAVY,
        activebackground="#D8B879",
        activeforeground=NAVY,
        relief="flat",
        cursor="hand2",
        command=root.destroy
    ).pack(pady=10)


# REGISTRATION SCREEN


def show_registration_screen():

    clear_screen()

    tk.Label(
        root,
        text="Create Your Account",
        font=("Georgia", 26, "bold"),
        bg=NAVY,
        fg=GOLD
    ).pack(pady=25)

    # FIRST NAME
    tk.Label(root, text="First Name", bg=NAVY, fg=WHITE).pack()
    first_name_entry = tk.Entry(
        root, bg=WHITE, fg=NAVY,
        insertbackground=NAVY, font=("Arial", 12), relief="flat"
    )
    first_name_entry.pack(pady=5, ipady=5)

    # LAST NAME
    tk.Label(root, text="Last Name", bg=NAVY, fg=WHITE).pack()
    last_name_entry = tk.Entry(
        root, bg=WHITE, fg=NAVY,
        insertbackground=NAVY, font=("Arial", 12), relief="flat"
    )
    last_name_entry.pack(pady=5, ipady=5)

    # EMAIL
    tk.Label(root, text="Email Address", bg=NAVY, fg=WHITE).pack()
    email_entry = tk.Entry(
        root, bg=WHITE, fg=NAVY,
        insertbackground=NAVY, font=("Arial", 12), relief="flat"
    )
    email_entry.pack(pady=5, ipady=5)

    # PHONE
    tk.Label(root, text="Phone Number", bg=NAVY, fg=WHITE).pack()
    phone_entry = tk.Entry(
        root, bg=WHITE, fg=NAVY,
        insertbackground=NAVY, font=("Arial", 12), relief="flat"
    )
    phone_entry.pack(pady=5, ipady=5)

    # PASSWORD
    tk.Label(root, text="Password", bg=NAVY, fg=WHITE).pack()
    password_entry = tk.Entry(
        root, bg=WHITE, fg=NAVY,
        insertbackground=NAVY, font=("Arial", 12), relief="flat",
        show="*"
    )
    password_entry.pack(pady=5, ipady=5)

    # CREATE ACCOUNT BUTTON
    tk.Button(
        root,
        text="Create Account",
       command=lambda: register_customer(
    first_name_entry.get(),
    last_name_entry.get(),
    email_entry.get(),
    phone_entry.get(),
    password_entry.get()
),
        bg=GOLD,
        fg=NAVY,
        activebackground="#D8B879",
        activeforeground=NAVY,
        font=("Arial", 12, "bold"),
        relief="flat",
        cursor="hand2",
        width=20,
        pady=8
    ).pack(pady=15)

    # BACK BUTTON
    tk.Button(
        root,
        text="Back to Welcome",
        command=show_welcome_screen,
        bg=GOLD,
        fg=NAVY,
        activebackground="#D8B879",
        activeforeground=NAVY,
        font=("Arial", 11, "bold"),
        relief="flat",
        cursor="hand2",
        width=20,
        pady=6
    ).pack(pady=5)


    def submit_registration():

        first_name = first_name_entry.get().strip()
        last_name = last_name_entry.get().strip()
        email = email_entry.get().strip().lower()
        phone = phone_entry.get().strip()
        password = password_entry.get()

        if not all([first_name, last_name, email, phone, password]):
            messagebox.showerror("Error", "Please fill in all fields.")
            return

        if email in customers:
            messagebox.showerror(
                "Error",
                "An account with this email already exists."
            )
            return

        hashed_password = hashlib.sha256(
            password.encode()
        ).hexdigest()

        customers[email] = {
            "first_name": first_name,
            "last_name": last_name,
            "phone": phone,
            "password": hashed_password
        }

        save_customers()

        messagebox.showinfo(
            "Success",
            "Your account has been created successfully!"
        )

        show_login_screen()

    tk.Button(
        root,
        text="Register",
        font=("Arial", 13),
        width=20,
        command=submit_registration
    ).pack(pady=15)

    tk.Button(
        root,
        text="Back",
        command=show_welcome_screen
    ).pack()


# LOGIN SCREEN



# LOGIN SCREEN

def show_login_screen():

    clear_screen()

    # PAGE TITLE
    tk.Label(
        root,
        text="CUSTOMER LOGIN",
        font=("Georgia", 26, "bold"),
        bg=NAVY,
        fg=GOLD
    ).pack(pady=60)

    # EMAIL
    tk.Label(
        root,
        text="Email Address",
        font=("Arial", 11),
        bg=NAVY,
        fg=WHITE
    ).pack()

    email_entry = tk.Entry(
        root,
        bg=WHITE,
        fg=NAVY,
        insertbackground=NAVY,
        font=("Arial", 12),
        width=30,
        relief="flat"
    )
    email_entry.pack(pady=8, ipady=5)

    # PASSWORD
    tk.Label(
        root,
        text="Password",
        font=("Arial", 11),
        bg=NAVY,
        fg=WHITE
    ).pack()

    password_entry = tk.Entry(
        root,
        bg=WHITE,
        fg=NAVY,
        insertbackground=NAVY,
        font=("Arial", 12),
        width=30,
        relief="flat",
        show="*"
    )
    password_entry.pack(pady=8, ipady=5)

    # SHOW / HIDE PASSWORD
    def toggle_password():

        if password_entry.cget("show") == "*":
            password_entry.config(show="")
            eye_button.config(text="Hide")
        else:
            password_entry.config(show="*")
            eye_button.config(text="Show")

    eye_button = tk.Button(
        root,
        text="Show",
        command=toggle_password,
        bg=NAVY,
        fg=GOLD,
        relief="flat",
        cursor="hand2"
    )
    eye_button.pack(pady=3)

    # LOGIN BUTTON
    tk.Button(
        root,
        text="Login",
        command=lambda: login_customer(
            email_entry.get(),
            password_entry.get()
        ),
        bg=GOLD,
        fg=NAVY,
        activebackground="#D8B879",
        activeforeground=NAVY,
        font=("Arial", 12, "bold"),
        relief="flat",
        cursor="hand2",
        width=20,
        pady=8
    ).pack(pady=20)

    # BACK BUTTON
    tk.Button(
        root,
        text="Back to Welcome",
        command=show_welcome_screen,
        bg=GOLD,
        fg=NAVY,
        activebackground="#D8B879",
        activeforeground=NAVY,
        font=("Arial", 11, "bold"),
        relief="flat",
        cursor="hand2",
        width=20,
        pady=6
    ).pack(pady=5)

# CUSTOMER DASHBOARD

def show_customer_dashboard(email):

    clear_screen()

    customer = customers[email]

    title = tk.Label(
        root,
        text=f"Welcome, {customer['first_name']}!",
        font=("Arial", 24, "bold"),
        bg="#101B35",
        fg="white"
    )
    title.pack(pady=60)

    tk.Button(
    root,
    text="Order Pizza",
    command=lambda: show_order_screen(email),
    bg=GOLD,
    fg=NAVY
).pack(pady=10)

    tk.Button(
        root,
        text="View Profile",
        font=("Arial", 14),
        width=25,
        command=lambda: show_profile_screen(email)
    ).pack(pady=12)

    tk.Button(
        root,
        text="Update Profile",
        font=("Arial", 14),
        width=25,
        command=lambda: show_update_profile_screen(email)
    ).pack(pady=12)

    tk.Button(
        root,
        text="Logout",
        font=("Arial", 14),
        width=25,
        command=show_welcome_screen
    ).pack(pady=12)


# VIEW CUSTOMER PROFILE

def show_profile_screen(email):

    clear_screen()

    customer = customers[email]

    tk.Label(
        root,
        text="MY PROFILE",
        font=("Arial", 24, "bold"),
        bg="#101B35",
        fg="white"
    ).pack(pady=40)

    details = [
        f"First Name: {customer['first_name']}",
        f"Last Name: {customer['last_name']}",
        f"Email: {email}",
        f"Phone: {customer['phone']}"
    ]

    for detail in details:
        tk.Label(
            root,
            text=detail,
            font=("Arial", 14),
            bg="#101B35",
            fg="white"
        ).pack(pady=10)

    tk.Button(
        root,
        text="Back to Dashboard",
        command=lambda: show_customer_dashboard(email)
    ).pack(pady=30)


# UPDATE CUSTOMER PROFILE

def show_update_profile_screen(email):

    clear_screen()

    customer = customers[email]

    tk.Label(
        root,
        text="UPDATE MY PROFILE",
        font=("Arial", 24, "bold"),
        bg="#101B35",
        fg="white"
    ).pack(pady=40)

    tk.Label(root, text="First Name").pack()
    first_name_entry = tk.Entry(root, font=("Arial", 13), width=30)
    first_name_entry.pack(pady=5)
    first_name_entry.insert(0, customer["first_name"])

    tk.Label(root, text="Last Name").pack()
    last_name_entry = tk.Entry(root, font=("Arial", 13), width=30)
    last_name_entry.pack(pady=5)
    last_name_entry.insert(0, customer["last_name"])

    tk.Label(root, text="Phone Number").pack()
    phone_entry = tk.Entry(root, font=("Arial", 13), width=30)
    phone_entry.pack(pady=5)
    phone_entry.insert(0, customer["phone"])

    def save_changes():

        first_name = first_name_entry.get().strip()
        last_name = last_name_entry.get().strip()
        phone = phone_entry.get().strip()

        if not all([first_name, last_name, phone]):
            messagebox.showerror(
                "Error",
                "Please fill in all fields."
            )
            return

        customers[email]["first_name"] = first_name
        customers[email]["last_name"] = last_name
        customers[email]["phone"] = phone

        save_customers()

        messagebox.showinfo(
            "Success",
            "Your profile has been updated!"
        )

        show_customer_dashboard(email)

    tk.Button(
        root,
        text="Save Changes",
        font=("Arial", 13),
        width=20,
        command=save_changes
    ).pack(pady=20)

    tk.Button(
        root,
        text="Back to Dashboard",
        command=lambda: show_customer_dashboard(email)
    ).pack()



# DISPLAY PIZZA MENU

def show_pizza_menu():

    print("\n========== PIZZERIA MENU ==========\n")

    for pizza, prices in pizza_menu.items():

        print(f"\n---- {pizza} ----")

        for size, price in prices.items():
            print(f"{size.capitalize()}: ₦{price:,}")

        print()


# DISPLAY AVAILABLE TOPPINGS

def show_toppings():

    print("\n======= AVAILABLE TOPPINGS =======\n")

    for category, items in toppings.items():

        print(category)

        for item in items:
            print(f"  - {item}: ₦{topping_prices[item]:,}")

        print()


# DISPLAY TOPPINGS WITH PRICES

def show_toppings_with_prices():

    print("\n======= CUSTOMIZE YOUR PIZZA =======")

    for category, items in toppings.items():

        print(f"\n{category}")

        for item in items:

            price = topping_prices[item]

            print(f"{item}: ₦{price:,}")


def select_toppings():

    selected_toppings = []

    show_toppings_with_prices()

    print("\nEnter the names of the toppings you want.")
    print("Type 'done' when you have finished selecting.")

    while True:

        choice = input("\nChoose a topping: ").strip().title()

        if choice.lower() == "done":
            break

        if choice in topping_prices:

            if choice not in selected_toppings:

                selected_toppings.append(choice)

                print(f"{choice} added to your pizza.")

            else:
                print("You have already selected that topping.")

        else:
            print("Sorry, that topping is unavailable.")

    return selected_toppings



# CREATE CUSTOMER ORDER

def create_order():

    print("\n========== PLACE YOUR ORDER ==========")

    pizza_choice = input("\nWhat kind of pizza would you like? ").strip().lower()
    pizza_choice = next(
    (pizza for pizza in pizza_menu if pizza.lower() == pizza_choice),
    None
)

    if pizza_choice in pizza_menu:

        print(f"\n{pizza_choice} pizza is available.")

        size = input(
            "\nWhat size would you like? (small/medium/large): "
        ).strip().lower()

        if size in pizza_menu[pizza_choice]:

            price = pizza_menu[pizza_choice][size]

            quantity = input("\nHow many pizzas would you like? ")

            quantity = int(quantity)

            total_price = price * quantity

            selected_toppings = select_toppings()

            topping_total = 0

            for topping in selected_toppings:
                topping_total += topping_prices[topping]

            total_price += topping_total * quantity

            order = {
    "pizza": pizza_choice,
    "size": size,
    "quantity": quantity,
    "price": price,
    "toppings": selected_toppings,
    "topping_cost": topping_total,
    "total": total_price
}

            cart.append(order)

            print("\n========== ORDER SUMMARY ==========")
            print(f"Pizza: {pizza_choice}")
            print(f"Size: {size.capitalize()}")
            print(f"Quantity: {quantity}")
            print(f"Price per pizza: ₦{price:,}")
            print(f"Total price: ₦{total_price:,}")
            print(f"Toppings: {', '.join(selected_toppings) if selected_toppings else 'None'}")
            print(f"Topping cost per pizza: ₦{topping_total:,}")
            print(f"Total price: ₦{total_price:,}")

            print("\nThank you for choosing our pizzeria!")

        else:
            print("\nSorry, that pizza size is unavailable.")

    else:
        print("\nSorry, we don't have that pizza on our menu.")




def show_cart():

    print("\n========== YOUR SHOPPING CART ==========")

    grand_total = 0

    if not cart:
        print("Your shopping cart is empty.")
        return

    for order in cart:

        grand_total += order["total"]

        print("\n------------------------------")
        print(f"Pizza: {order['pizza']}")
        print(f"Size: {order['size'].capitalize()}")
        print(f"Quantity: {order['quantity']}")
        print(f"Toppings: {', '.join(order['toppings']) if order['toppings'] else 'None'}")
        print(f"Order total: ₦{order['total']:,}")

    print("\n==============================")
    print(f"Grand Total: ₦{grand_total:,}")



# RUN PROGRAM

# while True:

#     create_order()

#     choice = input("\nWould you like to order another pizza? (yes/no): ")

#     if choice.lower() != "yes":
#         break


def save_order(transaction_reference, selected_method, amount_paid, grand_total):

    with open("orders.csv", "a", newline="") as file:

        writer = csv.writer(file)

        if file.tell() == 0:
            writer.writerow([
                "Transaction Reference",
                "Date",
                "Order Details",
                "Grand Total",
                "Payment Method",
                "Amount Paid",
                "Change"
            ])

        order_details = []

        for order in cart:
            details = (
                f"{order['pizza']} - {order['size']} - "
                f"Quantity: {order['quantity']} - "
                f"Toppings: {', '.join(order['toppings']) or 'None'}"
            )

            order_details.append(details)

        writer.writerow([
            transaction_reference,
            datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            " | ".join(order_details),
            grand_total,
            selected_method,
            amount_paid,
            amount_paid - grand_total
        ])



def process_payment():

    if not cart:
        print("\nYour shopping cart is empty. No payment required.")
        return

    grand_total = sum(order["total"] for order in cart)

    print("\n======= PAYMENT =======")
    print(f"Amount to pay: ₦{grand_total:,}")

    print("\nSelect your payment method:")
    print("1. Bank Transfer")
    print("2. Debit/Credit Card")
    print("3. Apple Pay")
    print("4. Google Pay")
    print("5. PayPal")

    payment_methods = {
        "1": "Bank Transfer",
        "2": "Debit/Credit Card",
        "3": "Apple Pay",
        "4": "Google Pay",
        "5": "PayPal"
    }

    payment_choice = input("\nChoose payment method: ")

    if payment_choice not in payment_methods:
        print("Invalid payment method.")
        return

    selected_method = payment_methods[payment_choice]

    transaction_reference = f"TXN-{uuid.uuid4().hex[:12].upper()}"

    print(f"\nPayment method: {selected_method}")
    print(f"Transaction reference: {transaction_reference}")

    try:
        amount_paid = int(
            input("Enter payment amount: ₦").replace(",", "")
        )

        if amount_paid <= 0:
            print("Please enter a valid payment amount.")
            return

    except ValueError:
        print("Invalid amount. Please enter numbers only.")
        return
        
        print("\nProcessing payment...")
        payment_status = "Pending"

    if amount_paid >= grand_total:

        change = amount_paid - grand_total

        save_order(
    transaction_reference,
    selected_method,
    amount_paid,
    grand_total
)

        payment_status = "Successful"

        print("\n======= PAYMENT SUCCESSFUL =======")
        print(f"Payment method: {selected_method}")
        print(f"Transaction reference: {transaction_reference}")
        print(f"Payment status: {payment_status}")
        print(f"Amount paid: ₦{amount_paid:,}")
        print(f"Change: ₦{change:,}")

        print("\nThank you for ordering with us!")

    else:
        payment_status = "Failed"
        print("\nInsufficient payment.")
        print(f"Transaction reference: {transaction_reference}")
        print(f"Payment status: {payment_status}")
        print(f"Outstanding balance: ₦{grand_total - amount_paid:,}")



# show_cart()
# process_payment()
# load_customers()




# START APPLICATION

# PIZZA ORDERING SCREEN


# PIZZA ORDERING SCREEN



# PIZZA ORDERING SCREEN

def show_order_screen(email):

    clear_screen()

    # PAGE TITLE

    tk.Label(
        root,
        text="ORDER YOUR PIZZA",
        font=("Georgia", 26, "bold"),
        bg=NAVY,
        fg=GOLD
    ).pack(pady=15)

    # PIZZA SELECTION

    tk.Label(
        root,
        text="Choose Your Pizza",
        bg=NAVY,
        fg=WHITE
    ).pack()

    pizza_choice = tk.StringVar()
    pizza_choice.set(list(pizza_menu.keys())[0])

    tk.OptionMenu(
        root,
        pizza_choice,
        *pizza_menu.keys()
    ).pack(pady=5)

    # SIZE SELECTION

    tk.Label(
        root,
        text="Choose Your Size",
        bg=NAVY,
        fg=WHITE
    ).pack()

    size_choice = tk.StringVar()
    size_choice.set("small")

    tk.OptionMenu(
        root,
        size_choice,
        "small",
        "medium",
        "large"
    ).pack(pady=5)

    # BASE PRICE DISPLAY

    price_label = tk.Label(
        root,
        text="Price per pizza: ₦0",
        font=("Arial", 12, "bold"),
        bg=NAVY,
        fg=GOLD
    )
    price_label.pack(pady=5)

    # QUANTITY

    tk.Label(
        root,
        text="Quantity",
        bg=NAVY,
        fg=WHITE
    ).pack()

    quantity_entry = tk.Entry(
        root,
        font=("Arial", 12),
        width=10
    )
    quantity_entry.pack(pady=5)
    quantity_entry.insert(0, "1")

    # TOPPINGS SECTION

    tk.Label(
        root,
        text="CUSTOMIZE YOUR PIZZA",
        font=("Georgia", 16, "bold"),
        bg=NAVY,
        fg=GOLD
    ).pack(pady=8)

    tk.Label(
        root,
        text="Select extra toppings (hold Ctrl to select multiple):",
        bg=NAVY,
        fg=WHITE
    ).pack()

    # TOPPING LIST

    topping_list = tk.Listbox(
        root,
        selectmode=tk.MULTIPLE,
        height=7,
        width=40,
        font=("Arial", 10),
        bg=WHITE,
        fg=NAVY,
        selectbackground=GOLD,
        relief="flat",
        exportselection=False
    )

    topping_names = []

    for category, items in toppings.items():

        for item in items:

            topping_names.append(item)

            topping_list.insert(
                tk.END,
                f"{item} - ₦{topping_prices[item]:,}"
            )

    topping_list.pack(pady=5)

    # TOTAL PRICE DISPLAY

    total_label = tk.Label(
        root,
        text="Total: ₦0",
        font=("Arial", 16, "bold"),
        bg=NAVY,
        fg=GOLD
    )
    total_label.pack(pady=8)

    # PRICE CALCULATION

    def update_price(*args):

        selected_pizza = pizza_choice.get()
        selected_size = size_choice.get()

        price = pizza_menu[selected_pizza][selected_size]

        price_label.config(
            text=f"Price per pizza: ₦{price:,}"
        )

        selected_indices = topping_list.curselection()

        selected_toppings = [
            topping_names[index]
            for index in selected_indices
        ]

        topping_total = sum(
            topping_prices[item]
            for item in selected_toppings
        )

        try:
            quantity = int(quantity_entry.get())

            if quantity < 1:
                quantity = 1

        except ValueError:
            quantity = 1

        total = (price + topping_total) * quantity

        total_label.config(
            text=f"Total: ₦{total:,}"
        )

    # AUTOMATIC PRICE UPDATES

    pizza_choice.trace_add("write", update_price)
    size_choice.trace_add("write", update_price)

    quantity_entry.bind(
        "<KeyRelease>",
        update_price
    )

    topping_list.bind(
        "<<ListboxSelect>>",
        update_price
    )

    update_price()

    # ADD TO CART

    def add_to_cart():

        selected_pizza = pizza_choice.get()
        selected_size = size_choice.get()

        try:
            quantity = int(quantity_entry.get())

            if quantity < 1:
                raise ValueError

        except ValueError:
            messagebox.showerror(
                "Invalid Quantity",
                "Please enter a valid quantity."
            )
            return

        price = pizza_menu[selected_pizza][selected_size]

        selected_indices = topping_list.curselection()

        selected_toppings = [
            topping_names[index]
            for index in selected_indices
        ]

        topping_total = sum(
            topping_prices[item]
            for item in selected_toppings
        )

        total_price = (price + topping_total) * quantity

        order = {
            "pizza": selected_pizza,
            "size": selected_size,
            "quantity": quantity,
            "price": price,
            "toppings": selected_toppings,
            "topping_cost": topping_total,
            "total": total_price
        }

        cart.append(order)

        messagebox.showinfo(
            "Added to Cart",
            f"{selected_pizza} added to your cart!\n\n"
            f"Quantity: {quantity}\n"
            f"Total: ₦{total_price:,}"
        )

    tk.Button(
        root,
        text="Add to Cart",
        command=add_to_cart,
        bg=GOLD,
        fg=NAVY,
        activebackground="#D8B879",
        activeforeground=NAVY,
        font=("Arial", 12, "bold"),
        relief="flat",
        cursor="hand2",
        width=20,
        pady=8
    ).pack(pady=8)

    # BACK BUTTON

    tk.Button(
        root,
        text="Back to Dashboard",
        command=lambda: show_customer_dashboard(email),
        bg=GOLD,
        fg=NAVY,
        font=("Arial", 10, "bold"),
        relief="flat",
        cursor="hand2",
        width=20,
        pady=5
    ).pack(pady=5)


load_customers()

show_welcome_screen()

root.mainloop()

   
 
  

    

