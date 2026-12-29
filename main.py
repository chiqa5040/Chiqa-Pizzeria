import uuid
import csv
from datetime import datetime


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

while True:

    create_order()

    choice = input("\nWould you like to order another pizza? (yes/no): ")

    if choice.lower() != "yes":
        break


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



show_cart()
process_payment()



