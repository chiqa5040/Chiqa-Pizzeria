import tkinter as tk
from tkinter import ttk, messagebox
import json
import csv
import hashlib
import uuid
from datetime import datetime
from pathlib import Path

# ============================================================
# CHIQA'S PIZZERIA | Desktop ordering application
# ============================================================

BASE_DIR = Path(__file__).resolve().parent
CUSTOMERS_FILE = BASE_DIR / "customers.json"
ORDERS_FILE = BASE_DIR / "orders.csv"

NAVY = "#101B35"
NAVY_LIGHT = "#192947"
PANEL = "#223451"
GOLD = "#C6A568"
GOLD_LIGHT = "#E2C58D"
CREAM = "#F7F3EA"
WHITE = "#FFFFFF"
MUTED = "#AAB5C5"
GREEN = "#4D9B78"
RED = "#C96868"

# ============================================================
# PIZZA MENU
# ============================================================

MENU = {
    "Classic": {
        "Margherita": {
            "description": "Tomato, mozzarella, fresh basil",
            "prices": {
                "Small": 3500,
                "Medium": 4500,
                "Large": 6000
            }
        },
        "Pepperoni": {
            "description": "Mozzarella, tomato sauce and pepperoni",
            "prices": {
                "Small": 4000,
                "Medium": 5200,
                "Large": 6800
            }
        },
        "Hawaiian": {
            "description": "Smoky ham, pineapple and mozzarella",
            "prices": {
                "Small": 3800,
                "Medium": 5000,
                "Large": 6500
            }
        },
        "Four Cheese": {
            "description": "Mozzarella, cheddar, parmesan and feta",
            "prices": {
                "Small": 4200,
                "Medium": 5500,
                "Large": 7200
            }
        },
    },

    "Specialty": {
        "BBQ Chicken": {
            "description": "Grilled chicken, BBQ sauce and red onion",
            "prices": {
                "Small": 4500,
                "Medium": 5800,
                "Large": 7500
            }
        },
        "Chicken Suya": {
            "description": "Suya-spiced chicken, peppers and onions",
            "prices": {
                "Small": 4500,
                "Medium": 5800,
                "Large": 7500
            }
        },
        "Meat Lovers": {
            "description": "Pepperoni, beef, sausage and chicken",
            "prices": {
                "Small": 5000,
                "Medium": 6500,
                "Large": 8500
            }
        },
        "Peri-Peri Chicken": {
            "description": "Spicy peri-peri chicken and creamy cheese",
            "prices": {
                "Small": 4700,
                "Medium": 6100,
                "Large": 7900
            }
        },
        "Chicken Alfredo": {
            "description": "Creamy Alfredo sauce, chicken and herbs",
            "prices": {
                "Small": 4700,
                "Medium": 6100,
                "Large": 7900
            }
        },
        "Beef Suya": {
            "description": "Spiced beef suya, onions and peppers",
            "prices": {
                "Small": 4800,
                "Medium": 6200,
                "Large": 8100
            }
        },
    },

    "Vegetarian": {
        "Veggie Supreme": {
            "description": "Mushrooms, olives, peppers, onion and spinach",
            "prices": {
                "Small": 4000,
                "Medium": 5200,
                "Large": 6800
            }
        },
        "Garden Fresh": {
            "description": "Tomatoes, sweet corn, peppers and fresh basil",
            "prices": {
                "Small": 3800,
                "Medium": 4900,
                "Large": 6400
            }
        },
    },
}

# ============================================================
# TOPPINGS
# ============================================================

TOPPING_GROUPS = {
    "Cheese": {
        "Mozzarella": 500,
        "Cheddar": 500,
        "Parmesan": 700,
        "Feta": 700
    },

    "Meat": {
        "Pepperoni": 800,
        "Grilled Chicken": 1000,
        "Chicken Suya": 1000,
        "Beef Suya": 1000,
        "Sausage": 700,
        "Bacon": 1000
    },

    "Vegetables": {
        "Jalapenos": 300,
        "Red Onions": 200,
        "Bell Peppers": 300,
        "Mushrooms": 400,
        "Black Olives": 400,
        "Pineapple": 300,
        "Spinach": 300
    },

    "Extras": {
        "Fresh Basil": 300,
        "Chilli Flakes": 200,
        "Olive Oil": 300
    },
}

TOPPING_PRICES = {
    name: price
    for group in TOPPING_GROUPS.values()
    for name, price in group.items()
}

DELIVERY_FEE = 1500

# ============================================================
# APPLICATION DATA
# ============================================================

customers = {}
cart = []
current_email = None


def money(value):
    return f"₦{value:,.0f}"


# ============================================================
# DATA STORAGE
# ============================================================

def load_data():

    global customers

    try:
        customers = json.loads(
            CUSTOMERS_FILE.read_text(encoding="utf-8")
        )

    except (FileNotFoundError, json.JSONDecodeError, OSError):
        customers = {}


def save_customers():

    CUSTOMERS_FILE.write_text(
        json.dumps(customers, indent=4),
        encoding="utf-8"
    )


def save_order(order):

    fields = [
        "order_id",
        "date",
        "customer_email",
        "customer_name",
        "phone",
        "address",
        "payment_method",
        "items",
        "subtotal",
        "delivery_fee",
        "total",
        "status"
    ]

    exists = ORDERS_FILE.exists()

    with ORDERS_FILE.open(
        "a",
        newline="",
        encoding="utf-8"
    ) as file:

        writer = csv.DictWriter(
            file,
            fieldnames=fields
        )

        if not exists:
            writer.writeheader()

        writer.writerow({
            key: order.get(key, "")
            for key in fields
        })


def load_orders(email=None):

    if not ORDERS_FILE.exists():
        return []

    with ORDERS_FILE.open(
        "r",
        newline="",
        encoding="utf-8"
    ) as file:

        rows = list(csv.DictReader(file))

    if email:
        rows = [
            row for row in rows
            if row.get("customer_email") == email
        ]

    return list(reversed(rows))


# ============================================================
# MAIN APPLICATION CLASS
# ============================================================

class PizzeriaApp:

    def __init__(self, root):

        self.root = root

        self.root.title("Chiqa's Pizzeria")
        self.root.geometry("1180x760")
        self.root.minsize(1000, 680)
        self.root.configure(bg=NAVY)

        self.style = ttk.Style()
        self.style.theme_use("clam")

        self.style.configure(
            "TCombobox",
            padding=7,
            fieldbackground=WHITE
        )

        self.style.configure(
            "Treeview",
            rowheight=30,
            font=("Arial", 10),
            background=WHITE,
            fieldbackground=WHITE
        )

        self.style.configure(
            "Treeview.Heading",
            font=("Arial", 10, "bold")
        )

        self.show_welcome()

    # ========================================================
    # REUSABLE INTERFACE ELEMENTS
    # ========================================================

    def clear(self):

        for widget in self.root.winfo_children():
            widget.destroy()

    def label(
        self,
        parent,
        text,
        size=11,
        color=WHITE,
        bold=False,
        font="Arial",
        **kwargs
    ):

        return tk.Label(
            parent,
            text=text,
            font=(
                font,
                size,
                "bold" if bold else "normal"
            ),
            bg=kwargs.pop("bg", parent.cget("bg")),
            fg=color,
            **kwargs
        )

    def button(
        self,
        parent,
        text,
        command,
        primary=True,
        width=None
    ):

        return tk.Button(
            parent,
            text=text,
            command=command,
            font=("Arial", 10, "bold"),
            bg=GOLD if primary else PANEL,
            fg=NAVY if primary else WHITE,
            activebackground=GOLD_LIGHT,
            activeforeground=NAVY,
            relief="flat",
            bd=0,
            cursor="hand2",
            padx=16,
            pady=10,
            width=width
        )

    def entry(self, parent, show=None):

        return tk.Entry(
            parent,
            font=("Arial", 11),
            bg=WHITE,
            fg=NAVY,
            insertbackground=NAVY,
            relief="flat",
            bd=0,
            show=show
        )

    def page_header(self, title, subtitle=""):

        head = tk.Frame(
            self.root,
            bg=NAVY
        )

        head.pack(
            fill="x",
            padx=30,
            pady=(24, 18)
        )

        self.label(
            head,
            "CHIQA'S",
            11,
            GOLD,
            True,
            "Georgia"
        ).pack(anchor="w")

        self.label(
            head,
            title,
            25,
            WHITE,
            True,
            "Georgia"
        ).pack(anchor="w", pady=(4, 0))

        if subtitle:

            self.label(
                head,
                subtitle,
                10,
                MUTED
            ).pack(anchor="w", pady=(5, 0))

    # ========================================================
    # WELCOME SCREEN
    # ========================================================

    def show_welcome(self):

        self.clear()

        wrap = tk.Frame(
            self.root,
            bg=NAVY
        )

        wrap.place(
            relx=.5,
            rely=.48,
            anchor="center"
        )

        self.label(
            wrap,
            "CHIQA'S",
            17,
            GOLD,
            True,
            "Georgia"
        ).pack()

        self.label(
            wrap,
            "PIZZERIA",
            42,
            WHITE,
            True,
            "Georgia"
        ).pack(pady=(0, 8))

        self.label(
            wrap,
            "GOOD FOOD. GREAT COMPANY. YOUR PERFECT PIZZA.",
            10,
            GOLD_LIGHT,
            True
        ).pack(pady=(0, 35))

        self.label(
            wrap,
            "Handcrafted favourites, made just the way you like them.",
            12,
            MUTED
        ).pack(pady=(0, 28))

        self.button(
            wrap,
            "CREATE AN ACCOUNT",
            self.show_register,
            True,
            28
        ).pack(pady=7)

        self.button(
            wrap,
            "CUSTOMER LOGIN",
            self.show_login,
            False,
            28
        ).pack(pady=7)

        self.label(
            wrap,
            "A little slice of happiness.",
            10,
            MUTED
        ).pack(pady=(28, 0))

    # ========================================================
    # REGISTRATION
    # ========================================================

    def show_register(self):

        self.clear()

        self.page_header(
            "Create your account",
            "Join Chiqa's Pizzeria and start building your perfect order."
        )

        card = tk.Frame(
            self.root,
            bg=PANEL,
            padx=35,
            pady=25
        )

        card.pack(padx=30, pady=5)

        fields = {}

        for key, caption in [
            ("first", "First name"),
            ("last", "Last name"),
            ("email", "Email address"),
            ("phone", "Phone number"),
            ("password", "Password")
        ]:

            self.label(
                card,
                caption,
                10,
                GOLD_LIGHT,
                True,
                bg=PANEL
            ).pack(anchor="w", pady=(8, 4))

            field = self.entry(
                card,
                "*" if key == "password" else None
            )

            field.pack(fill="x", ipady=9)

            fields[key] = field

        def submit():

            first = fields["first"].get().strip()
            last = fields["last"].get().strip()
            email = fields["email"].get().strip().lower()
            phone = fields["phone"].get().strip()
            password = fields["password"].get()

            if not all([first, last, email, phone, password]):

                messagebox.showerror(
                    "Missing details",
                    "Please complete every field."
                )
                return

            if "@" not in email or "." not in email.split("@")[-1]:

                messagebox.showerror(
                    "Invalid email",
                    "Enter a valid email address."
                )
                return

            if len(password) < 6:

                messagebox.showerror(
                    "Password too short",
                    "Use at least 6 characters."
                )
                return

            if email in customers:

                messagebox.showerror(
                    "Account exists",
                    "An account with this email already exists."
                )
                return

            customers[email] = {
                "first_name": first,
                "last_name": last,
                "phone": phone,
                "password": hashlib.sha256(
                    password.encode()
                ).hexdigest()
            }

            save_customers()

            messagebox.showinfo(
                "Account created",
                "Your account is ready. Please log in."
            )

            self.show_login()

        self.button(
            card,
            "CREATE ACCOUNT",
            submit
        ).pack(fill="x", pady=(22, 8))

        self.button(
            card,
            "BACK",
            self.show_welcome,
            False
        ).pack(fill="x")

    # ========================================================
    # LOGIN
    # ========================================================

    def show_login(self):

        self.clear()

        self.page_header(
            "Welcome back",
            "Log in to continue to your pizzeria account."
        )

        card = tk.Frame(
            self.root,
            bg=PANEL,
            padx=38,
            pady=32
        )

        card.pack(padx=30, pady=15)

        self.label(
            card,
            "Email address",
            10,
            GOLD_LIGHT,
            True,
            bg=PANEL
        ).pack(anchor="w", pady=(5, 5))

        email = self.entry(card)
        email.pack(fill="x", ipady=10, pady=(0, 15))

        self.label(
            card,
            "Password",
            10,
            GOLD_LIGHT,
            True,
            bg=PANEL
        ).pack(anchor="w", pady=(5, 5))

        password = self.entry(card, "*")
        password.pack(fill="x", ipady=10, pady=(0, 18))

        def submit():

            address = email.get().strip().lower()
            user = customers.get(address)

            digest = hashlib.sha256(
                password.get().encode()
            ).hexdigest()

            if not user or user.get("password") != digest:

                messagebox.showerror(
                    "Login failed",
                    "Your email or password is incorrect."
                )
                return

            self.login(address)

        self.button(
            card,
            "LOGIN",
            submit
        ).pack(fill="x", pady=5)

        self.button(
            card,
            "BACK",
            self.show_welcome,
            False
        ).pack(fill="x", pady=5)

        email.focus_set()

    def login(self, email):

        global current_email, cart

        current_email = email
        cart = []

        self.show_dashboard()

    def logout(self):

        global current_email, cart

        if messagebox.askyesno(
            "Log out",
            "Are you sure you want to log out?"
        ):

            current_email = None
            cart = []

            self.show_welcome()

    # ========================================================
    # MAIN APPLICATION LAYOUT
    # ========================================================

    def shell(self, title, subtitle=""):

        self.clear()

        outer = tk.Frame(
            self.root,
            bg=NAVY
        )

        outer.pack(
            fill="both",
            expand=True
        )

        sidebar = tk.Frame(
            outer,
            bg=NAVY_LIGHT,
            width=220
        )

        sidebar.pack(
            side="left",
            fill="y"
        )

        sidebar.pack_propagate(False)

        self.label(
            sidebar,
            "CHIQA'S",
            13,
            GOLD,
            True,
            "Georgia",
            bg=NAVY_LIGHT
        ).pack(anchor="w", padx=22, pady=(28, 0))

        self.label(
            sidebar,
            "PIZZERIA",
            21,
            WHITE,
            True,
            "Georgia",
            bg=NAVY_LIGHT
        ).pack(anchor="w", padx=22, pady=(0, 25))

        links = [
            ("Dashboard", self.show_dashboard),
            ("Order Pizza", self.show_menu),
            ("My Cart", self.show_cart),
            ("Order History", self.show_history),
            ("My Profile", self.show_profile)
        ]

        for text, action in links:

            tk.Button(
                sidebar,
                text=text,
                command=action,
                anchor="w",
                font=("Arial", 10, "bold"),
                bg=NAVY_LIGHT,
                fg=WHITE,
                activebackground=PANEL,
                activeforeground=GOLD,
                relief="flat",
                bd=0,
                padx=22,
                pady=13,
                cursor="hand2"
            ).pack(fill="x")

        tk.Frame(
            sidebar,
            bg=PANEL,
            height=1
        ).pack(fill="x", padx=18, pady=18)

        self.button(
            sidebar,
            "LOG OUT",
            self.logout,
            False
        ).pack(side="bottom", fill="x", padx=18, pady=22)

        content = tk.Frame(
            outer,
            bg=NAVY
        )

        content.pack(
            side="left",
            fill="both",
            expand=True
        )

        self.label(
            content,
            title,
            25,
            WHITE,
            True,
            "Georgia",
            bg=NAVY
        ).pack(anchor="w", padx=30, pady=(27, 3))

        if subtitle:

            self.label(
                content,
                subtitle,
                10,
                MUTED,
                bg=NAVY
            ).pack(anchor="w", padx=30, pady=(0, 18))

        body = tk.Frame(
            content,
            bg=NAVY
        )

        body.pack(
            fill="both",
            expand=True,
            padx=30,
            pady=(8, 25)
        )

        return body

    # ========================================================
    # CUSTOMER DASHBOARD
    # ========================================================

    def show_dashboard(self):

        user = customers[current_email]

        body = self.shell(
            f"Hello, {user['first_name']}.",
            "Welcome to your table. What are you in the mood for today?"
        )

        hero = tk.Frame(
            body,
            bg=PANEL,
            padx=28,
            pady=25
        )

        hero.pack(
            fill="x",
            pady=(0, 18)
        )

        self.label(
            hero,
            "MADE FRESH. MADE FOR YOU.",
            10,
            GOLD,
            True,
            bg=PANEL
        ).pack(anchor="w")

        self.label(
            hero,
            "Your next favourite pizza\nis only a few clicks away.",
            23,
            WHITE,
            True,
            "Georgia",
            bg=PANEL,
            justify="left"
        ).pack(anchor="w", pady=10)

        self.button(
            hero,
            "EXPLORE THE MENU",
            self.show_menu
        ).pack(anchor="w", pady=(8, 0))

        stats = tk.Frame(
            body,
            bg=NAVY
        )

        stats.pack(
            fill="x",
            pady=8
        )

        order_count = len(
            load_orders(current_email)
        )

        total_items = sum(
            item["quantity"]
            for item in cart
        )

        for heading, value in [
            ("YOUR ORDERS", str(order_count)),
            ("ITEMS IN CART", str(total_items)),
            ("DELIVERY", "₦1,500")
        ]:

            box = tk.Frame(
                stats,
                bg=PANEL,
                padx=18,
                pady=18
            )

            box.pack(
                side="left",
                fill="both",
                expand=True,
                padx=(0, 10)
            )

            self.label(
                box,
                heading,
                9,
                MUTED,
                True,
                bg=PANEL
            ).pack(anchor="w")

            self.label(
                box,
                value,
                20,
                GOLD,
                True,
                "Georgia",
                bg=PANEL
            ).pack(anchor="w", pady=(7, 0))

        self.label(
            body,
            "CUSTOMER FAVOURITES",
            11,
            GOLD,
            True,
            bg=NAVY
        ).pack(anchor="w", pady=(20, 10))

        row = tk.Frame(
            body,
            bg=NAVY
        )

        row.pack(fill="x")

        for name, desc in [
            ("Pepperoni", "A timeless classic"),
            ("Chicken Suya", "A local favourite"),
            ("Margherita", "Simple and beautiful")
        ]:

            box = tk.Frame(
                row,
                bg=PANEL,
                padx=15,
                pady=16
            )

            box.pack(
                side="left",
                fill="both",
                expand=True,
                padx=(0, 10)
            )

            self.label(
                box,
                "✦",
                18,
                GOLD,
                bg=PANEL
            ).pack(anchor="w")

            self.label(
                box,
                name,
                13,
                WHITE,
                True,
                "Georgia",
                bg=PANEL
            ).pack(anchor="w", pady=(4, 2))

            self.label(
                box,
                desc,
                9,
                MUTED,
                bg=PANEL
            ).pack(anchor="w")

    # ========================================================
    # MENU
    # ========================================================

    def all_pizzas(self):

        result = []

        for category, pizzas in MENU.items():

            for name, details in pizzas.items():

                result.append(
                    (category, name, details)
                )

        return result

    def show_menu(self):

        body = self.shell(
            "Our menu",
            "Choose a pizza, select your size and make it yours."
        )

        top = tk.Frame(
            body,
            bg=NAVY
        )

        top.pack(
            fill="x",
            pady=(0, 10)
        )

        category = tk.StringVar(value="All")

        ttk.Combobox(
            top,
            textvariable=category,
            values=["All"] + list(MENU.keys()),
            state="readonly",
            width=18
        ).pack(side="left", ipady=5)

        search = self.entry(top)

        search.pack(
            side="left",
            padx=10,
            ipady=8,
            fill="x",
            expand=True
        )

        search.insert(0, "Search pizzas...")

        canvas = tk.Canvas(
            body,
            bg=NAVY,
            highlightthickness=0
        )

        scrollbar = ttk.Scrollbar(
            body,
            orient="vertical",
            command=canvas.yview
        )

        listing = tk.Frame(
            canvas,
            bg=NAVY
        )

        listing.bind(
            "<Configure>",
            lambda e: canvas.configure(
                scrollregion=canvas.bbox("all")
            )
        )

        canvas.create_window(
            (0, 0),
            window=listing,
            anchor="nw"
        )

        canvas.configure(
            yscrollcommand=scrollbar.set
        )

        canvas.pack(
            side="left",
            fill="both",
            expand=True
        )

        scrollbar.pack(
            side="right",
            fill="y"
        )

        def render(*_):

            for widget in listing.winfo_children():
                widget.destroy()

            chosen_cat = category.get()
            term = search.get().lower()

            pizzas = [
                item
                for item in self.all_pizzas()
                if (
                    chosen_cat == "All"
                    or item[0] == chosen_cat
                )
                and term in item[1].lower()
            ]

            if not pizzas:

                self.label(
                    listing,
                    "No pizzas match your search.",
                    12,
                    MUTED,
                    bg=NAVY
                ).pack(pady=30)

                return

            for cat, name, details in pizzas:

                card = tk.Frame(
                    listing,
                    bg=PANEL,
                    padx=17,
                    pady=15
                )

                card.pack(
                    fill="x",
                    pady=6
                )

                head = tk.Frame(
                    card,
                    bg=PANEL
                )

                head.pack(fill="x")

                self.label(
                    head,
                    name,
                    15,
                    WHITE,
                    True,
                    "Georgia",
                    bg=PANEL
                ).pack(side="left")

                self.label(
                    head,
                    cat.upper(),
                    8,
                    GOLD,
                    True,
                    bg=PANEL
                ).pack(side="right")

                self.label(
                    card,
                    details["description"],
                    9,
                    MUTED,
                    bg=PANEL
                ).pack(anchor="w", pady=5)

                price_text = "   •   ".join(
                    f"{size}: {money(price)}"
                    for size, price in details["prices"].items()
                )

                self.label(
                    card,
                    price_text,
                    9,
                    GOLD_LIGHT,
                    True,
                    bg=PANEL
                ).pack(anchor="w", pady=(0, 8))

                self.button(
                    card,
                    "CUSTOMIZE & ADD",
                    lambda n=name: self.show_customize(n)
                ).pack(anchor="e")

        category.trace_add("write", render)

        search.bind(
            "<KeyRelease>",
            render
        )

        search.bind(
            "<FocusIn>",
            lambda e: search.delete(0, "end")
            if search.get() == "Search pizzas..."
            else None
        )

        render()

    # ========================================================
    # PIZZA CUSTOMIZATION
    # ========================================================

    def show_customize(self, pizza_name):

        details = next(
            details
            for _, name, details in self.all_pizzas()
            if name == pizza_name
        )

        body = self.shell(
            "Customize your pizza",
            f"{pizza_name}  |  {details['description']}"
        )

        panel = tk.Frame(
            body,
            bg=PANEL,
            padx=24,
            pady=20
        )

        panel.pack(
            fill="both",
            expand=True
        )

        self.label(
            panel,
            "CHOOSE YOUR SIZE",
            10,
            GOLD,
            True,
            bg=PANEL
        ).pack(anchor="w")

        size = tk.StringVar(value="Medium")

        sizes = tk.Frame(
            panel,
            bg=PANEL
        )

        sizes.pack(
            anchor="w",
            pady=8
        )

        for option in details["prices"]:

            tk.Radiobutton(
                sizes,
                text=f"{option}  ·  {money(details['prices'][option])}",
                variable=size,
                value=option,
                bg=PANEL,
                fg=WHITE,
                selectcolor=NAVY,
                activebackground=PANEL,
                activeforeground=GOLD,
                font=("Arial", 10)
            ).pack(side="left", padx=(0, 15))

        self.label(
            panel,
            "EXTRA TOPPINGS",
            10,
            GOLD,
            True,
            bg=PANEL
        ).pack(anchor="w", pady=(12, 5))

        qty_row = tk.Frame(
            panel,
            bg=PANEL
        )

        qty_row.pack(
            anchor="w",
            pady=(0, 12)
        )

        self.label(
            qty_row,
            "Quantity",
            10,
            WHITE,
            bg=PANEL
        ).pack(side="left", padx=(0, 12))

        quantity = tk.Spinbox(
            qty_row,
            from_=1,
            to=20,
            width=5,
            font=("Arial", 11)
        )

        quantity.pack(
            side="left",
            ipady=4
        )

        selected = {}

        topping_canvas = tk.Canvas(
            panel,
            bg=PANEL,
            height=205,
            highlightthickness=0
        )

        topping_scroll = ttk.Scrollbar(
            panel,
            orient="vertical",
            command=topping_canvas.yview
        )

        topping_inner = tk.Frame(
            topping_canvas,
            bg=PANEL
        )

        topping_inner.bind(
            "<Configure>",
            lambda e: topping_canvas.configure(
                scrollregion=topping_canvas.bbox("all")
            )
        )

        topping_canvas.create_window(
            (0, 0),
            window=topping_inner,
            anchor="nw"
        )

        topping_canvas.configure(
            yscrollcommand=topping_scroll.set
        )

        topping_canvas.pack(
            side="left",
            fill="both",
            expand=True
        )

        topping_scroll.pack(
            side="right",
            fill="y"
        )

        for group, items in TOPPING_GROUPS.items():

            self.label(
                topping_inner,
                group,
                9,
                GOLD_LIGHT,
                True,
                bg=PANEL
            ).pack(anchor="w", pady=(8, 2))

            for topping, price in items.items():

                var = tk.BooleanVar(value=False)
                selected[topping] = var

                tk.Checkbutton(
                    topping_inner,
                    text=f"{topping}  (+{money(price)})",
                    variable=var,
                    bg=PANEL,
                    fg=WHITE,
                    selectcolor=NAVY,
                    activebackground=PANEL,
                    activeforeground=GOLD,
                    font=("Arial", 9)
                ).pack(anchor="w")

        total_label = self.label(
            body,
            "Estimated total: ₦0",
            16,
            GOLD,
            True,
            "Georgia",
            bg=NAVY
        )

        total_label.pack(
            anchor="e",
            pady=10
        )

        def calculate(*_):

            try:
                count = max(1, int(quantity.get()))
            except ValueError:
                count = 1

            extra = sum(
                TOPPING_PRICES[name]
                for name, var in selected.items()
                if var.get()
            )

            total = (
                details["prices"][size.get()] + extra
            ) * count

            total_label.config(
                text=f"Estimated total: {money(total)}"
            )

        for var in selected.values():
            var.trace_add("write", calculate)

        size.trace_add("write", calculate)

        quantity.config(command=calculate)
        quantity.bind("<KeyRelease>", calculate)

        calculate()

        def add():

            try:
                count = int(quantity.get())

            except ValueError:

                messagebox.showerror(
                    "Invalid quantity",
                    "Enter a valid quantity."
                )
                return

            if count < 1 or count > 20:

                messagebox.showerror(
                    "Invalid quantity",
                    "Quantity must be between 1 and 20."
                )
                return

            extras = [
                name
                for name, var in selected.items()
                if var.get()
            ]

            unit = (
                details["prices"][size.get()]
                + sum(TOPPING_PRICES[name] for name in extras)
            )

            cart.append({
                "pizza": pizza_name,
                "size": size.get(),
                "quantity": count,
                "toppings": extras,
                "unit_price": unit,
                "total": unit * count
            })

            messagebox.showinfo(
                "Added to cart",
                f"{count} × {pizza_name} added to your cart."
            )

            self.show_cart()

        actions = tk.Frame(
            body,
            bg=NAVY
        )

        actions.pack(
            fill="x",
            pady=8
        )

        self.button(
            actions,
            "ADD TO CART",
            add
        ).pack(side="right")

        self.button(
            actions,
            "BACK TO MENU",
            self.show_menu,
            False
        ).pack(side="left")

    # ========================================================
    # SHOPPING CART
    # ========================================================

    def show_cart(self):

        body = self.shell(
            "Your shopping cart",
            "Review your selections before checkout."
        )

        if not cart:

            empty = tk.Frame(
                body,
                bg=PANEL,
                padx=25,
                pady=35
            )

            empty.pack(
                fill="x",
                pady=25
            )

            self.label(
                empty,
                "Your cart is waiting for something delicious.",
                15,
                WHITE,
                True,
                "Georgia",
                bg=PANEL
            ).pack(pady=8)

            self.button(
                empty,
                "BROWSE THE MENU",
                self.show_menu
            ).pack(pady=10)

            return

        list_frame = tk.Frame(
            body,
            bg=NAVY
        )

        list_frame.pack(
            fill="both",
            expand=True
        )

        canvas = tk.Canvas(
            list_frame,
            bg=NAVY,
            highlightthickness=0
        )

        scroll = ttk.Scrollbar(
            list_frame,
            orient="vertical",
            command=canvas.yview
        )

        inner = tk.Frame(
            canvas,
            bg=NAVY
        )

        inner.bind(
            "<Configure>",
            lambda e: canvas.configure(
                scrollregion=canvas.bbox("all")
            )
        )

        canvas.create_window(
            (0, 0),
            window=inner,
            anchor="nw"
        )

        canvas.configure(
            yscrollcommand=scroll.set
        )

        canvas.bind(
            "<Configure>",
            lambda e: canvas.itemconfigure(
                "all",
                width=e.width
            )
        )

        canvas.pack(
            side="left",
            fill="both",
            expand=True
        )

        scroll.pack(
            side="right",
            fill="y"
        )

        for index, item in enumerate(cart):

            card = tk.Frame(
                inner,
                bg=PANEL,
                padx=16,
                pady=13
            )

            card.pack(
                fill="x",
                pady=5
            )

            line = tk.Frame(
                card,
                bg=PANEL
            )

            line.pack(fill="x")

            self.label(
                line,
                f"{item['quantity']} × {item['pizza']}",
                13,
                WHITE,
                True,
                "Georgia",
                bg=PANEL
            ).pack(side="left")

            self.label(
                line,
                money(item["total"]),
                13,
                GOLD,
                True,
                bg=PANEL
            ).pack(side="right")

            topping_text = (
                ", ".join(item["toppings"])
                if item["toppings"]
                else "No extra toppings"
            )

            self.label(
                card,
                f"{item['size']}  |  {topping_text}",
                9,
                MUTED,
                bg=PANEL
            ).pack(anchor="w", pady=5)

            self.button(
                card,
                "REMOVE",
                lambda i=index: self.remove_cart_item(i),
                False
            ).pack(anchor="e")

        subtotal = sum(
            item["total"]
            for item in cart
        )

        summary = tk.Frame(
            body,
            bg=PANEL,
            padx=18,
            pady=15
        )

        summary.pack(
            fill="x",
            pady=12
        )

        self.label(
            summary,
            f"Subtotal: {money(subtotal)}",
            13,
            WHITE,
            True,
            bg=PANEL
        ).pack(anchor="e")

        self.label(
            summary,
            "Delivery fee is calculated at checkout.",
            9,
            MUTED,
            bg=PANEL
        ).pack(anchor="e", pady=3)

        actions = tk.Frame(
            body,
            bg=NAVY
        )

        actions.pack(fill="x")

        self.button(
            actions,
            "CONTINUE SHOPPING",
            self.show_menu,
            False
        ).pack(side="left")

        self.button(
            actions,
            "PROCEED TO CHECKOUT",
            self.show_checkout
        ).pack(side="right")

    def remove_cart_item(self, index):

        if 0 <= index < len(cart):
            cart.pop(index)

        self.show_cart()

    # ========================================================
    # CHECKOUT
    # ========================================================

    def show_checkout(self):

        if not cart:

            messagebox.showwarning(
                "Empty cart",
                "Add a pizza before checking out."
            )

            self.show_menu()
            return

        body = self.shell(
            "Checkout",
            "Confirm your delivery details and payment preference."
        )

        user = customers[current_email]

        left = tk.Frame(
            body,
            bg=PANEL,
            padx=20,
            pady=18
        )

        left.pack(
            side="left",
            fill="both",
            expand=True,
            padx=(0, 12)
        )

        right = tk.Frame(
            body,
            bg=PANEL,
            padx=20,
            pady=18
        )

        right.pack(
            side="right",
            fill="y"
        )

        self.label(
            left,
            "DELIVERY DETAILS",
            11,
            GOLD,
            True,
            bg=PANEL
        ).pack(anchor="w", pady=(0, 12))

        fields = {}

        for key, caption, initial in [
            (
                "name",
                "Full name",
                f"{user['first_name']} {user['last_name']}"
            ),
            ("phone", "Phone number", user["phone"]),
            ("address", "Delivery address", "")
        ]:

            self.label(
                left,
                caption,
                9,
                GOLD_LIGHT,
                True,
                bg=PANEL
            ).pack(anchor="w", pady=(8, 4))

            field = self.entry(left)

            field.pack(
                fill="x",
                ipady=9
            )

            field.insert(0, initial)
            fields[key] = field

        self.label(
            left,
            "Delivery instructions (optional)",
            9,
            GOLD_LIGHT,
            True,
            bg=PANEL
        ).pack(anchor="w", pady=(12, 4))

        notes = tk.Text(
            left,
            height=3,
            font=("Arial", 10),
            bg=WHITE,
            fg=NAVY,
            relief="flat"
        )

        notes.pack(fill="x")

        self.label(
            left,
            "PAYMENT METHOD",
            11,
            GOLD,
            True,
            bg=PANEL
        ).pack(anchor="w", pady=(18, 6))

        method = tk.StringVar(
            value="Pay on delivery"
        )

        for option in [
            "Pay on delivery",
            "Bank transfer (simulation)",
            "Card payment (simulation)"
        ]:

            tk.Radiobutton(
                left,
                text=option,
                variable=method,
                value=option,
                bg=PANEL,
                fg=WHITE,
                selectcolor=NAVY,
                activebackground=PANEL,
                activeforeground=GOLD,
                font=("Arial", 9)
            ).pack(anchor="w", pady=3)

        subtotal = sum(
            item["total"]
            for item in cart
        )

        total = subtotal + DELIVERY_FEE

        self.label(
            right,
            "ORDER SUMMARY",
            11,
            GOLD,
            True,
            bg=PANEL
        ).pack(anchor="w", pady=(0, 15))

        for item in cart:

            self.label(
                right,
                f"{item['quantity']} × {item['pizza']} ({item['size']})",
                9,
                WHITE,
                bg=PANEL
            ).pack(anchor="w", pady=3)

            self.label(
                right,
                money(item["total"]),
                9,
                GOLD_LIGHT,
                bg=PANEL
            ).pack(anchor="e")

        tk.Frame(
            right,
            bg=GOLD,
            height=1
        ).pack(fill="x", pady=12)

        self.label(
            right,
            f"Subtotal: {money(subtotal)}",
            10,
            WHITE,
            bg=PANEL
        ).pack(anchor="e", pady=4)

        self.label(
            right,
            f"Delivery: {money(DELIVERY_FEE)}",
            10,
            WHITE,
            bg=PANEL
        ).pack(anchor="e", pady=4)

        self.label(
            right,
            f"TOTAL: {money(total)}",
            17,
            GOLD,
            True,
            "Georgia",
            bg=PANEL
        ).pack(anchor="e", pady=15)

        self.label(
            right,
            "Demo checkout only. No real payment is collected.",
            8,
            MUTED,
            bg=PANEL,
            wraplength=220,
            justify="right"
        ).pack(anchor="e", pady=(0, 12))

        def place_order():

            name = fields["name"].get().strip()
            phone = fields["phone"].get().strip()
            address = fields["address"].get().strip()

            if not name or not phone or not address:

                messagebox.showerror(
                    "Missing details",
                    "Please enter your name, phone number and delivery address."
                )

                return

            if method.get() != "Pay on delivery":

                confirmed = messagebox.askyesno(
                    "Simulated payment",
                    "This is a demonstration only. No money will be charged. "
                    f"Mark this order as paid using '{method.get()}'?"
                )

                if not confirmed:
                    return

            order_id = (
                "CHI-"
                + datetime.now().strftime("%y%m%d")
                + "-"
                + uuid.uuid4().hex[:6].upper()
            )

            order = {
                "order_id": order_id,
                "date": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                "customer_email": current_email,
                "customer_name": name,
                "phone": phone,
                "address": address,
                "payment_method": method.get(),
                "items": json.dumps(cart, ensure_ascii=False),
                "subtotal": subtotal,
                "delivery_fee": DELIVERY_FEE,
                "total": total,
                "status": "Placed"
            }

            save_order(order)

            receipt_items = [
                dict(item)
                for item in cart
            ]

            cart.clear()

            self.show_receipt(
                order,
                receipt_items,
                notes.get("1.0", "end").strip()
            )

        actions = tk.Frame(
            body,
            bg=NAVY
        )

        actions.pack(
            side="bottom",
            fill="x",
            pady=(12, 0)
        )

        self.button(
            actions,
            "BACK TO CART",
            self.show_cart,
            False
        ).pack(side="left")

        self.button(
            actions,
            "PLACE ORDER",
            place_order
        ).pack(side="right")

    # ========================================================
    # ORDER RECEIPT
    # ========================================================

    def show_receipt(self, order, items, notes=""):

        body = self.shell(
            "Order confirmed",
            "Thank you for choosing Chiqa's Pizzeria."
        )

        card = tk.Frame(
            body,
            bg=PANEL,
            padx=25,
            pady=22
        )

        card.pack(
            fill="both",
            expand=True
        )

        self.label(
            card,
            "YOUR ORDER IS CONFIRMED",
            16,
            GOLD,
            True,
            "Georgia",
            bg=PANEL
        ).pack(anchor="w")

        self.label(
            card,
            f"Reference: {order['order_id']}",
            11,
            WHITE,
            True,
            bg=PANEL
        ).pack(anchor="w", pady=(8, 3))

        self.label(
            card,
            f"Date: {order['date']}   |   Status: {order['status']}",
            9,
            MUTED,
            bg=PANEL
        ).pack(anchor="w")

        tk.Frame(
            card,
            bg=GOLD,
            height=1
        ).pack(fill="x", pady=12)

        for item in items:

            extras = (
                ", ".join(item["toppings"])
                if item["toppings"]
                else "No extra toppings"
            )

            self.label(
                card,
                f"{item['quantity']} × {item['pizza']} ({item['size']})  —  {money(item['total'])}",
                10,
                WHITE,
                True,
                bg=PANEL
            ).pack(anchor="w", pady=3)

            self.label(
                card,
                f"Extras: {extras}",
                8,
                MUTED,
                bg=PANEL
            ).pack(anchor="w", pady=(0, 5))

        tk.Frame(
            card,
            bg=GOLD,
            height=1
        ).pack(fill="x", pady=10)

        self.label(
            card,
            f"Subtotal: {money(int(order['subtotal']))}",
            10,
            WHITE,
            bg=PANEL
        ).pack(anchor="e", pady=2)

        self.label(
            card,
            f"Delivery: {money(int(order['delivery_fee']))}",
            10,
            WHITE,
            bg=PANEL
        ).pack(anchor="e", pady=2)

        self.label(
            card,
            f"TOTAL: {money(int(order['total']))}",
            17,
            GOLD,
            True,
            "Georgia",
            bg=PANEL
        ).pack(anchor="e", pady=8)

        self.label(
            card,
            f"Deliver to: {order['customer_name']} · {order['phone']} · {order['address']}",
            9,
            MUTED,
            bg=PANEL,
            wraplength=700,
            justify="left"
        ).pack(anchor="w", pady=5)

        self.label(
            card,
            f"Payment: {order['payment_method']}",
            9,
            MUTED,
            bg=PANEL
        ).pack(anchor="w")

        if notes:

            self.label(
                card,
                f"Instructions: {notes}",
                9,
                MUTED,
                bg=PANEL,
                wraplength=700
            ).pack(anchor="w", pady=5)

        actions = tk.Frame(
            body,
            bg=NAVY
        )

        actions.pack(
            fill="x",
            pady=12
        )

        self.button(
            actions,
            "ORDER AGAIN",
            self.show_menu
        ).pack(side="right")

        self.button(
            actions,
            "VIEW ORDER HISTORY",
            self.show_history,
            False
        ).pack(side="left")

    # ========================================================
    # ORDER HISTORY
    # ========================================================

    def show_history(self):

        body = self.shell(
            "Order history",
            "Your previous orders are saved on this computer."
        )

        rows = load_orders(current_email)

        if not rows:

            self.label(
                body,
                "You have not placed an order yet.",
                13,
                MUTED,
                bg=NAVY
            ).pack(pady=35)

            self.button(
                body,
                "EXPLORE THE MENU",
                self.show_menu
            ).pack()

            return

        table_frame = tk.Frame(
            body,
            bg=NAVY
        )

        table_frame.pack(
            fill="both",
            expand=True
        )

        columns = (
            "order_id",
            "date",
            "total",
            "status",
            "payment_method"
        )

        table = ttk.Treeview(
            table_frame,
            columns=columns,
            show="headings"
        )

        headings = {
            "order_id": "ORDER REFERENCE",
            "date": "DATE",
            "total": "TOTAL",
            "status": "STATUS",
            "payment_method": "PAYMENT"
        }

        for key in columns:

            table.heading(
                key,
                text=headings[key]
            )

            table.column(
                key,
                width=150,
                anchor="w"
            )

        scroll = ttk.Scrollbar(
            table_frame,
            orient="vertical",
            command=table.yview
        )

        table.configure(
            yscrollcommand=scroll.set
        )

        table.pack(
            side="left",
            fill="both",
            expand=True
        )

        scroll.pack(
            side="right",
            fill="y"
        )

        for row in rows:

            table.insert(
                "",
                "end",
                values=(
                    row["order_id"],
                    row["date"],
                    money(float(row["total"])),
                    row["status"],
                    row["payment_method"]
                )
            )

        def details():

            selected = table.selection()

            if not selected:

                messagebox.showwarning(
                    "Select an order",
                    "Choose an order to view its details."
                )

                return

            order_id = table.item(
                selected[0],
                "values"
            )[0]

            row = next(
                item
                for item in rows
                if item["order_id"] == order_id
            )

            try:
                items = json.loads(row["items"])

            except (KeyError, json.JSONDecodeError):
                items = []

            self.show_receipt(
                row,
                items
            )

        self.button(
            body,
            "VIEW SELECTED ORDER",
            details
        ).pack(anchor="e", pady=12)

    # ========================================================
    # CUSTOMER PROFILE
    # ========================================================

    def show_profile(self):

        body = self.shell(
            "My profile",
            "Your account information."
        )

        user = customers[current_email]

        panel = tk.Frame(
            body,
            bg=PANEL,
            padx=25,
            pady=22
        )

        panel.pack(
            fill="x",
            pady=10
        )

        fields = {}

        for key, caption in [
            ("first_name", "First name"),
            ("last_name", "Last name"),
            ("phone", "Phone number")
        ]:

            self.label(
                panel,
                caption,
                9,
                GOLD_LIGHT,
                True,
                bg=PANEL
            ).pack(anchor="w", pady=(8, 4))

            field = self.entry(panel)

            field.pack(
                fill="x",
                ipady=9
            )

            field.insert(
                0,
                user.get(key, "")
            )

            fields[key] = field

        self.label(
            panel,
            "Email address",
            9,
            GOLD_LIGHT,
            True,
            bg=PANEL
        ).pack(anchor="w", pady=(12, 4))

        self.label(
            panel,
            current_email,
            10,
            WHITE,
            bg=PANEL
        ).pack(anchor="w")

        def update():

            values = {
                key: field.get().strip()
                for key, field in fields.items()
            }

            if not all(values.values()):

                messagebox.showerror(
                    "Missing details",
                    "Please complete all fields."
                )

                return

            customers[current_email].update(values)

            save_customers()

            messagebox.showinfo(
                "Saved",
                "Your profile has been updated."
            )

            self.show_profile()

        self.button(
            panel,
            "SAVE CHANGES",
            update
        ).pack(anchor="e", pady=(18, 0))


# ============================================================
# START APPLICATION
# ============================================================

if __name__ == "__main__":

    load_data()

    root = tk.Tk()

    app = PizzeriaApp(root)

    root.mainloop()