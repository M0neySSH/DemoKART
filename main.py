import sqlite3
from pathlib import Path
from datetime import datetime
import time, os, string, random, math
import pyqrcode # pip install pyqrcode pypng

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
    os.system('cls' if os.name == 'nt' else 'clear')


def get_valid_input(prompt, type_=str):
    """
    UNIT 5: Defensive Programming Helper.
    Handles user input exceptions to prevent crashes.
    """
    while True:
        try:
            value = input(prompt)
            if type_ == int:
                return int(value)
            elif type_ == float:
                return float(value)
            return value.strip()
        except ValueError:
            print(f"\t>>> Invalid Input! Please enter a valid {type_.__name__}.")


def print_info():
    '''Prints the information about the application'''
    clear_console()
    print("""
    ********************************
    **     WELCOME TO DemoKART    **
    ********************************
    **   - Dev: Maneesh Bisht     **    
    ********************************

    ================================
    Select an option:
    ================================
    1. Register a new user.
    2. Show all users.
    3. Delete a user.
    4. Add an item to the shop.
    5. Delete an item from the shop.
    6. Show all items from shop.
    7. Update an item in the shop.
    8. Buy items from the shop.
    9. Show total sales.
    10. Exit.
    """)
    select_option()


def select_option():
    '''Allows user to select an option and call the desired function.'''
    try:
        option = get_valid_input('>>> Select an option [1-10]:\t', int)
        clear_console()
        if option > 10 or option < 1:
            print("Invalid option. Try again.\n")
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
    print("""
    ================================
    Register a new user.
    ================================
    """)
    try:
        name = get_valid_input("\t>>> Name:\t")
        email = get_valid_input("\t>>> Email:\t")
        phone = get_valid_input("\t>>> Phone:\t")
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
        print(f"\n\tUser registered successfully.\n\tUnique User ID:\t | {unique_id} | <-- You will need to provide this unique ID while shopping with us.\n")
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
    text = """
    ================================
    Show all users.
    ================================
    """
    print(text)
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
            print(f"\tPage {page} of {pages}\n\t----------------\n")
            # Printing Header
            print("\tID\tUnique ID\t\tName\t\tEmail\t\t\t\t    Phone\n")
            for i in users_to_show:
                print(f"\t{i[0]}\t{i[1]}\t\t{i[2]}\t\t{i[3]}\t\t\t    {i[4]}")
            
            print("\n\t----------------\n\n")
            another = get_valid_input("1. Next Page\t2. Jump to Page 1\t3. Back to main screen\n>>> Select an option:\t", int)
            if another == 1:
                clear_console()
                print(text)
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
    print("""
    ================================
    Delete a user.
    ================================
    """)
    unique_id = get_valid_input("\t>>> Enter unique ID of the user you want to delete:\t").upper().strip()
    try:
        cur.execute("SELECT * FROM users WHERE unique_id = ?", (unique_id,))
        data = cur.fetchone()
        if data:
            name = data[2]
            cur.execute("DELETE FROM users WHERE unique_id = ?", (unique_id,))
            conn.commit()
            print(f"\n\tUser [{name}] deleted successfully.\n")
        else:
            print(f"\n\tUser with unique id {unique_id} does not exist.\n")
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
    print("""
    ================================
    Add an item to the shop.
    ================================
    """)
    try:
        name = get_valid_input("\t>>> Name:\t").upper()
        price = get_valid_input("\t>>> Price:\t", float)
        quantity = get_valid_input("\t>>> Quantity:\t", int)
        cur.execute("""
            INSERT INTO shop (name, price, quantity)
            VALUES (?, ?, ?)
        """, (name, price, quantity))
        conn.commit()
        print(f"\n\tItem [{name}] added successfully.\n")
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
    print("""
    ================================
    Delete an item from the shop.
    ================================
    """)
    try:
        item_id = get_valid_input("\t>>> Enter ID of item you want to delete:\t", int)
        cur.execute("SELECT * FROM shop WHERE id = ?", (item_id,))
        data = cur.fetchone()
        if data:
            name = data[1]
            cur.execute("DELETE FROM shop WHERE id = ?", (item_id,))
            conn.commit()
            print(f"\n\tItem [{name}] deleted successfully.\n")
        else:
            print(f"\n\tItem with id {item_id} does not exist.\n")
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
    text = """
    ================================
    Show all items.
    ================================
    """
    print(text)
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
            print(f"\tPage {page} of {pages}\n\t----------------\n")
            # Printing Header
            print("\tID\tName\t\t\tPrice\t\t\t\tQuantity\n")
            for i in items_to_show:
                print(f"\t{i[0]}\t{i[1]}\t\t\t{i[2]}\t\t\t\t{i[3]}")
            
            print("\n\t----------------\n\n")
            another = get_valid_input("1. Next Page\t2. Jump to Page 1\t3. Back to main screen\n>>> Select an option:\t", int)
            if another == 1:
                clear_console()
                print(text)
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
    print("""
    ================================
    Update an item.
    ================================
    """)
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
            print(f"\n\tItem [{name}] updated successfully.\n")
        else:
            print(f"\n\tItem with id {item_id} does not exist.\n")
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
    print("""
    ================================
    Buy items from the shop.
    ================================
    """)
    cart = {}
    try:
        unique_id = get_valid_input("\t>>> Enter unique ID of the user:\t").upper()
        cur.execute("SELECT * FROM users WHERE unique_id = ?", (unique_id,))
        if not cur.fetchone():
            print(f"\n\tUser with unique id [{unique_id}] does not exist.\n")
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
            print("\tID\tName\t\t\tPrice\t\t\t\tQuantity\n")
            for i in items:
                print(f"\t{i[0]}\t{i[1]}\t\t\t{i[2]}\t\t\t\t{i[3]}")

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
                receipt = f"""
                PySHOP - Your Pythonic SHOP
                Receipt for user [{unique_id}]: {username}\n\tAddress: {address}\n\n"""
                total = 0       
                for item, qty in cart.items():
                    total += qty[0] * qty[1]
                    receipt += f"\tItem: {item} | Quantity: {qty[1]} | Price: {qty[0] * qty[1]}\n"
                receipt += f"\n\tGRAND TOTAL: {total}  |  TIME OF PURCHASE: {purchaseTime}"
                cur.execute("""INSERT INTO receipt (buyer_name, secret_id, date, total, description) VALUES (?, ?, ?, ?, ?)""", (username, unique_id, purchaseTime, total, receipt))
                conn.commit()
                clear_console()
                print(receipt)
                print(f"\n\tPlease pay [{total}] and collect your items.\n\tTHANK YOU FOR SHOPPING WITH US :D\n\tYou can also scan the qr code to get your receipt.")
                
                try:
                    code = pyqrcode.create(receipt)
                    # Ensuring directory exists just in case
                    if not os.path.exists(current_path):
                        os.makedirs(current_path)
                    code.png(Path(current_path / Path("receipt.png")), scale=3)
                except Exception as e:
                    print(f"Warning: Could not generate QR Code: {e}")

                input("Press Enter to continue...")
                print_info()
            else:
                print("\n\tCart is empty. Transaction cancelled.")
                time.sleep(2)
                print_info()

    except sqlite3.Error as e:
        print(f"Database Error: {e}")
        input("Press Enter to restart...")
        print_info()


def show_sales():
    '''Shows the total sales of the PySHOP.'''
    clear_console()
    print("""
    ================================
    Show sales.
    ================================
    """)
    try:
        cur.execute("SELECT * FROM receipt")
        data = cur.fetchall()
        if data:
            print("\tID\tBuyer Name\t\tDate\t\t\t\tTotal\n")
            for i in data:
                print(f"\t{i[0]}\t{i[1]}\t\t{i[3]}\t\t\t\t{i[4]}\n")
        else:
            print("\n\tNo sales yet.\n")
    except sqlite3.Error as e:
        print(f"Database Error: {e}")
        
    input("\n\tPress ENTER to go back to main screen...")
    print_info()


if __name__ == "__main__":
    try:
        print_info()
    except KeyboardInterrupt:
        print("\n\nExiting Program safely. Goodbye!")
        conn.close()
        exit()
