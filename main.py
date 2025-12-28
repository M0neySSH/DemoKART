import sqlite3
import re
from pathlib import Path
from datetime import datetime
import time, os, string, random, math
import pyqrcode # pip install pyqrcode pypng rich
from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich.prompt import Prompt, IntPrompt, FloatPrompt
from rich import box
from rich.align import Align

console = Console()

# ==============================================================================
# DemoKART: A Pythonic Shopping Cart Application (RAD Prototype)
# ------------------------------------------------------------------------------
# PARADIGM: Functional Programming (Modular Decomposition).
# ARCHITECTURE: 2-Tier (Client Application -> SQLite Database).
# SE UNIT 5: Implements Defensive Programming via extensive Exception Handling.
# SE UNIT 3: High Cohesion (Separated modules for User/Shop) & Low Coupling (via DB).
# ==============================================================================

current_path = Path(os.path.dirname(os.path.abspath(__file__)))
db_path = Path(current_path / "data.db").absolute()

if not os.path.exists(db_path):
    with open(db_path, 'wb') as f:
        pass

conn = sqlite3.connect(db_path)
cur = conn.cursor()


def create_required_tables():
    """
    Creates the required tables if they do not exist.
    UNIT 5 Maintenance: Ensuring database integrity on startup.
    """
    try:
        cur.execute("""
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                unique_id TEXT,
                name TEXT,
                email TEXT,
                phone TEXT,
                address TEXT
            )
        """)

        cur.execute("""
            CREATE TABLE IF NOT EXISTS receipt (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                buyer_name TEXT,
                secret_id TEXT,
                date TIMESTAMP,
                total FLOAT,
                description TEXT
            )
        """)

        cur.execute("""
            CREATE TABLE IF NOT EXISTS shop (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT,
                price FLOAT,
                quantity INTEGER
            )
        """)
        conn.commit()
    except sqlite3.Error as e:
        print(f"Error creating tables: {e}")
create_required_tables()



def generate_unique_id():
    '''Generates a random unique identifier.'''
    return ''.join(random.choice(string.ascii_uppercase + string.digits) for _ in range(6))

def clear_console():
    '''Clear the console.'''
    console.clear()


def get_valid_input(prompt, type_=str):
    """
    UNIT 5: Defensive Programming Helper.
    Handles user input exceptions to prevent crashes.
    """
    prompt = f"[bold cyan]{prompt.strip()}[/]"
    while True:
        try:
            if type_ == int:
                return IntPrompt.ask(prompt)
            elif type_ == float:
                return FloatPrompt.ask(prompt)
            return Prompt.ask(prompt)
        except ValueError:
            console.print(f"[bold red]\t>>> Invalid Input! Please enter a valid {type_.__name__}.[/]")


def get_valid_email(prompt):
    """
    UNIT 5: Defensive Programming - Email Validation.
    Ensures email follows proper format (contains @ and domain).
    """
    prompt = f"[bold cyan]{prompt.strip()}[/]"
    email_pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    while True:
        email = Prompt.ask(prompt)
        if re.match(email_pattern, email):
            return email
        console.print("[bold red]\t>>> Invalid Email! Please enter a valid email address (e.g., user@example.com).[/]")


def get_valid_phone(prompt):
    """
    UNIT 5: Defensive Programming - Phone Number Validation.
    Ensures phone number contains only digits (10 digits).
    """
    prompt = f"[bold cyan]{prompt.strip()}[/]"
    while True:
        phone = Prompt.ask(prompt)
        # Remove any spaces or dashes for validation
        cleaned_phone = phone.replace(' ', '').replace('-', '')
        if cleaned_phone.isdigit() and len(cleaned_phone) == 10:
            return cleaned_phone
        console.print("[bold red]\t>>> Invalid Phone Number! Please enter exactly 10 digits (numbers only).[/]")


def print_info():
    '''Prints the information about the application'''
    clear_console()
    
    menu_text = """
[bold green]1.[/] Register a new user
[bold green]2.[/] Show all users
[bold green]3.[/] Delete a user
[bold green]4.[/] Add an item to the shop
[bold green]5.[/] Delete an item from the shop
[bold green]6.[/] Show all items from shop
[bold green]7.[/] Update an item in the shop
[bold green]8.[/] Buy items from the shop
[bold green]9.[/] Show total sales
[bold green]10.[/] Exit
    """
    
    panel = Panel.fit(
        menu_text,
        title="[bold magenta]WELCOME TO DemoKART[/]",
        subtitle="[italic cyan]Dev: Maneesh Bisht[/]",
        border_style="blue",
        padding=(1, 4)
    )
    console.print(Align.center(panel))
    
    select_option()


def select_option():
    '''Allows user to select an option and call the desired function.'''
    try:
        option = get_valid_input('>>> Select an option [1-10]:', int)
        clear_console()
        if option > 10 or option < 1:
            console.print("[bold red]Invalid option. Try again.[/]\n")
            time.sleep(1)
            clear_console()
            print_info()
        
        # Dispatch table could be used here for better 'Functional' paradigm, 
        # but if/else is sufficient for this prototype.
        if option == 1:
            register_user()
        elif option == 2:
            show_users()
        elif option == 3:
            delete_user()
        elif option == 4:
            add_item()
        elif option == 5:
            delete_item()
        elif option == 6:
            show_items()
        elif option == 7:
            update_item()
        elif option == 8:
            buy_items()
        elif option == 9:
            show_sales()
        elif option == 10:
            exit()
    except Exception as e:
        print(f"An unexpected error occurred: {e}")
        input("Press Enter to restart...")
        print_info()


def register_user():
    '''Registers a user in the database.'''
    clear_console()

    console.rule("[bold green]Register New User[/]")
    try:
        name = get_valid_input("\t>>> Name:\t")
        email = get_valid_email("\t>>> Email:\t")
        phone = get_valid_phone("\t>>> Phone:\t")
        address = get_valid_input("\t>>> Address:\t")
        unique_id = generate_unique_id()
        
        # Keep generating unique_id until it is actually unique and doesn't exists in db already
        while True:
            cur.execute("SELECT * FROM users WHERE unique_id = ?", (unique_id,))
            if not cur.fetchone():
                break
            unique_id = generate_unique_id()

        cur.execute("""
            INSERT INTO users (name, email, phone, address, unique_id)
            VALUES (?, ?, ?, ?, ?)
        """, (name, email, phone, address, unique_id))
        conn.commit()

        console.print(Panel(f"User registered successfully.\nUnique User ID: [bold cyan]{unique_id}[/]\n(Save this ID for shopping)", title="Success", border_style="green"))
    except sqlite3.Error as e:
        print(f"Database Error: {e}")
    
    another = get_valid_input("Register another user?\n>>> Enter 1 for Yes, 2 for No:\t", int)
    if another == 1:
        register_user()
    else:
        time.sleep(1)
        print_info()


def show_users():
    '''Shows the users present in the database in a tabular form.'''
    clear_console()

    try:
        cur.execute("SELECT * FROM users")
        users = cur.fetchall()
        
        if not users:
            print("\tNo users found.")
            input("\nPress Enter to return...")
            print_info()
            return

        records_per_page = 5
        pages = math.ceil(len(users) / records_per_page)
        for page in range(1, pages + 1):
            users_to_show = users[(page-1)*records_per_page: (page-1)*records_per_page+records_per_page]
            table = Table(title=f"All Users (Page {page}/{pages})", box=box.ROUNDED)
            table.add_column("ID", style="cyan", no_wrap=True)
            table.add_column("Unique ID", style="magenta")
            table.add_column("Name", style="green")
            table.add_column("Email", style="blue")
            table.add_column("Phone", style="yellow")
            
            for i in users_to_show:
                table.add_row(str(i[0]), str(i[1]), str(i[2]), str(i[3]), str(i[4]))
            
            console.print(table)
            another = get_valid_input("1. Next Page\t2. Jump to Page 1\t3. Back to main screen\n>>> Select an option:\t", int)
            if another == 1:
                clear_console()

                continue
            elif another == 2:
                show_users()
            elif another == 3:
                break
    except sqlite3.Error as e:
        print(f"Database Error: {e}")
        input("Press Enter...")
    
    print_info()


def delete_user():
    '''Deletes a user from the database.'''
    clear_console()

    console.rule("[bold red]Delete User[/]")
    unique_id = get_valid_input("\t>>> Enter unique ID of the user you want to delete:\t").upper().strip()
    try:
        cur.execute("SELECT * FROM users WHERE unique_id = ?", (unique_id,))
        data = cur.fetchone()
        if data:
            name = data[2]
            cur.execute("DELETE FROM users WHERE unique_id = ?", (unique_id,))
            conn.commit()
            console.print(f"\n[green]User [[bold]{name}[/]] deleted successfully.[/]\n")
        else:
            console.print(f"\n[bold red]User with unique id {unique_id} does not exist.[/]\n")
    except sqlite3.Error as e:
        print(f"Database Error: {e}")

    another = get_valid_input("Delete another user?\n>>> Enter 1 for Yes, 2 for No:\t", int)
    if another == 1:
        delete_user()
    else:
        time.sleep(1)
        print_info()


def add_item():
    '''Adds a new item for the shop to the database.'''
    clear_console()

    console.rule("[bold blue]Add Shop Item[/]")
    try:
        name = get_valid_input("\t>>> Name:\t").upper()
        price = get_valid_input("\t>>> Price:\t", float)
        quantity = get_valid_input("\t>>> Quantity:\t", int)
        cur.execute("""
            INSERT INTO shop (name, price, quantity)
            VALUES (?, ?, ?)
        """, (name, price, quantity))
        conn.commit()

        console.print(f"\n[green]Item [[bold]{name}[/]] added successfully.[/]\n")
    except sqlite3.Error as e:
        print(f"Database Error: {e}")

    another = get_valid_input("Add another item?\n>>> Enter 1 for Yes, 2 for No:\t", int)
    if another == 1:
        add_item()
    else:
        time.sleep(1)
        print_info()


def delete_item():
    '''Deletes an item in the shop from the database.'''
    clear_console()

    console.rule("[bold red]Delete Shop Item[/]")
    try:
        item_id = get_valid_input("\t>>> Enter ID of item you want to delete:\t", int)
        cur.execute("SELECT * FROM shop WHERE id = ?", (item_id,))
        data = cur.fetchone()
        if data:
            name = data[1]
            cur.execute("DELETE FROM shop WHERE id = ?", (item_id,))
            conn.commit()
            console.print(f"\n[green]Item [[bold]{name}[/]] deleted successfully.[/]\n")
        else:
            console.print(f"\n[bold red]Item with id {item_id} does not exist.[/]\n")
    except sqlite3.Error as e:
        print(f"Database Error: {e}")

    another = get_valid_input("Delete another item?\n>>> Enter 1 for Yes, 2 for No:\t", int)
    if another == 1:
        delete_item()
    else:
        time.sleep(1)
        print_info()
        

def show_items():
    '''Shows the items present in the shop from the database in a tabular form.'''
    clear_console()

    try:
        cur.execute("SELECT * FROM shop")
        items = cur.fetchall()
        
        if not items:
            print("\tNo items in shop.")
            input("\nPress Enter to return...")
            print_info()
            return

        records_per_page = 5
        pages = math.ceil(len(items) / records_per_page)
        for page in range(1, pages + 1):
            items_to_show = items[(page-1)*records_per_page: (page-1)*records_per_page+records_per_page]
            table = Table(title=f"Shop Items (Page {page}/{pages})", box=box.ROUNDED)
            table.add_column("ID", style="cyan", justify="right")
            table.add_column("Name", style="bold white")
            table.add_column("Price", style="green", justify="right")
            table.add_column("Quantity", style="yellow", justify="right")
            
            for i in items_to_show:
                table.add_row(str(i[0]), str(i[1]), f"${i[2]:.2f}", str(i[3]))

            console.print(table)
            another = get_valid_input("1. Next Page\t2. Jump to Page 1\t3. Back to main screen\n>>> Select an option:\t", int)
            if another == 1:
                clear_console()

                continue
            elif another == 2:
                show_items()
            elif another == 3:
                break
    except sqlite3.Error as e:
        print(f"Database Error: {e}")
        input("Press Enter...")
    
    print_info()


def update_item():
    '''Updates an item from shop in the database'''
    clear_console()

    console.rule("[bold orange3]Update Shop Item[/]")
    try:
        item_id = get_valid_input("\t>>> Enter ID of item you want to update:\t", int)
        cur.execute("SELECT * FROM shop WHERE id = ?", (item_id,))
        data = cur.fetchone()
        if data:
            print(f"\tName: {data[1]}\tPrice: {data[2]}\tQuantity: {data[3]}\n")
            name = data[1]
            price = get_valid_input("\t>>> New Price:\t", float)
            quantity = get_valid_input("\t>>> New Quantity:\t", int)
            cur.execute("""
                UPDATE shop
                SET price = ?, quantity = ?
                WHERE id = ?
            """, (price, quantity, item_id))
            conn.commit()
            console.print(f"\n[green]Item [[bold]{name}[/]] updated successfully.[/]\n")
        else:
            console.print(f"\n[bold red]Item with id {item_id} does not exist.[/]\n")
    except sqlite3.Error as e:
        print(f"Database Error: {e}")

    another = get_valid_input("Update another item?\n>>> Enter 1 for Yes, 2 for No:\t", int)
    if another == 1:
        update_item()
    else:
        time.sleep(1)
        print_info()


def buy_items():
    '''Allows user to buy items from the shop and generates a receipt of the purchase and a qr code.'''
    clear_console()
    console.rule("[bold green]Buy Items[/]")
    cart = {}
    try:
        unique_id = get_valid_input("\t>>> Enter unique ID of the user:\t").upper()
        cur.execute("SELECT * FROM users WHERE unique_id = ?", (unique_id,))
        if not cur.fetchone():
            console.print(f"[bold red]\n\tUser with unique id [{unique_id}] does not exist.[/]\n")
            time.sleep(1)
            print_info()
        else:
            cur.execute("SELECT * FROM users WHERE unique_id = ?", (unique_id,))
            data = cur.fetchone()
            name = data[2]
            address = data[5]
            username = name
            print(f"\n\tUser [{name}] selected.\n")
            cur.execute("SELECT * FROM shop")
            items = cur.fetchall()
            
            table = Table(title="Available Items", box=box.ROUNDED)
            table.add_column("ID", style="cyan", justify="right")
            table.add_column("Name", style="bold white")
            table.add_column("Price", style="green", justify="right")
            table.add_column("Quantity", style="yellow", justify="right")
            
            for i in items:
                table.add_row(str(i[0]), i[1], f"${i[2]:.2f}", str(i[3]))
            console.print(table)

            stop = False
            while not stop:
                item_id = get_valid_input("\n\t>>> Enter ID of item you want to buy (Enter '123456' to checkout):\t", int)
                
                if item_id == 123456:
                    stop = True
                    continue

                cur.execute("SELECT * FROM shop WHERE id = ?", (item_id,))
                data = cur.fetchone()
                if data:
                    qty = get_valid_input("\t>>> Enter quantity:\t", int)
                    name = data[1]
                    price = data[2]
                    quantity = data[3]
                    if quantity > 0 and quantity >= qty:
                        cur.execute("""
                            UPDATE shop
                            SET quantity = ?
                            WHERE id = ?
                        """, (quantity-qty, item_id))
                        conn.commit()
                        print(f"\n\tItem Added To Cart: [{name}] | Quantity: {qty}\n")
                        cart[name] = [price, qty]
                    elif quantity < qty:
                        print(f"\n\tNot enough stock available for item [{name}].\n")
                    else:
                        print(f"\n\tItem [{name}] is out of stock.\n")
                else:
                    print(f"\n\tItem with id {item_id} does not exist.\n")
                
            if cart:
                purchaseTime = datetime.now()
                
                receipt_table = Table(box=box.SIMPLE, show_header=True)
                receipt_table.add_column("Item", style="cyan")
                receipt_table.add_column("Qty", justify="right")
                receipt_table.add_column("Price", justify="right")
                receipt_table.add_column("Total", justify="right", style="bold green")

                total = 0.0
                receipt_str_qr = f"PySHOP Receipt\nUser: {username} ({unique_id})\nDate: {purchaseTime}\n"
                
                for item_name, details in cart.items():
                    # details = [price, qty]
                    price = details[0]
                    qty = details[1]
                    line_total = price * qty
                    total += line_total
                    receipt_table.add_row(item_name, str(qty), f"${price:.2f}", f"${line_total:.2f}")
                    receipt_str_qr += f"{item_name} x{qty} = {line_total}\n"
                
                receipt_table.add_row("TOTAL", "", "", f"${total:.2f}", style="bold")
                receipt_str_qr += f"Grand Total: {total}"
                
                # DB Storage
                # Reconstruct string for DB description if needed or just use qr string
                cur.execute("""INSERT INTO receipt (buyer_name, secret_id, date, total, description) VALUES (?, ?, ?, ?, ?)""", (username, unique_id, purchaseTime, total, receipt_str_qr))
                conn.commit()
                
                clear_console()
                
                panel = Panel(
                    receipt_table,
                    title=f"Receipt for [bold]{username}[/]",
                    subtitle=f"[dim]{purchaseTime.strftime('%Y-%m-%d %H:%M')}[/]",
                    border_style="green"
                )
                console.print(Align.center(panel))
                console.print(f"\n[bold]Please pay [green]${total:.2f}[/green] and collect your items.[/]")
                console.print("[italic]THANK YOU FOR SHOPPING WITH US :D[/italic]")
                console.print("Scanning QR code...", style="dim")
                
                try:
                    code = pyqrcode.create(receipt_str_qr)
                    # Ensuring directory exists just in case
                    if not os.path.exists(current_path):
                        os.makedirs(current_path)
                    code.png(Path(current_path / Path("receipt.png")), scale=3)
                except Exception as e:
                    print(f"Warning: Could not generate QR Code: {e}")

                console.input("[bold]Press Enter to continue...[/]")
                print_info()
            else:
                console.print(Panel("Cart is empty. Transaction cancelled.", border_style="red"))
                time.sleep(2)
                print_info()

    except sqlite3.Error as e:
        print(f"Database Error: {e}")
        console.input("[bold red]Press Enter to restart...[/]")
        print_info()


def show_sales():
    '''Shows the total sales of the PySHOP.'''
    clear_console()

    console.rule("[bold magenta]Sales History[/]")
    try:
        cur.execute("SELECT * FROM receipt")
        data = cur.fetchall()
        if data:
            table = Table(title="Sales Records", box=box.ROUNDED)
            table.add_column("ID", style="cyan", justify="right")
            table.add_column("Buyer Name", style="bold white")
            table.add_column("Date", style="blue")
            table.add_column("Total", style="green", justify="right")

            for i in data:
                table.add_row(str(i[0]), str(i[1]), str(i[3]), f"${i[4]:.2f}")
            console.print(table)
        else:
            console.print(Panel("[yellow]No sales yet.[/]", title="Info", border_style="yellow"))
    except sqlite3.Error as e:
        print(f"Database Error: {e}")
        
    console.input("[bold]Press ENTER to go back to main screen...[/]")
    print_info()


if __name__ == "__main__":
    try:
        print_info()
    except KeyboardInterrupt:
        console.print("\n\n[bold green]Exiting Program safely. Goodbye![/]")
        conn.close()
        exit()
