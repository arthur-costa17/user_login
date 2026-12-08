# The class has not been used yet.
import hashlib
import psycopg2 as ps
import datetime as dt

def request_password(username):
     return input(f'Enter the password for {username}')
     
def Yes_no():
    answer = input('Y/n ')
    if answer in ['Y','']:
         return True
    else:
         return False

class User:
    def __init__(self,username: str, password: str, logged_in = False):
        self.username = username
        self.logged_in = logged_in
        self.password = password # How do I prevent someone just writing self.password? I mean that can only happen if they
        # acces the Python file. Is that an easy thing to do?

        # having a password as an attribute might be problematic.
    
    
    def log_in(self) -> None:
        entry = request_password(self.username)
        if entry != self.password:
             raise 'Wrong password!'
        if self.logged_in == True:
            print(f'{self.username} is already logged in!')
        else:
            self.logged_in = True
            print(f'{self.username} is now logged in')
    
    
    def log_out(self):
        entry = request_password(self.username)
        if entry != self.password:
            raise 'Wrong password!'
        if self.logged_in == False:
                print(f'{self.username} is already logged out!')
        else:
            self.logged_in = False
            print(f'{self.username} is now logged out!')
        

everything_string = "1234567890!@€£#$%^&*()-_=+qwertyuiop[{]}asdfghjkl;:''`~zxcvbnm,<.>/?"
single_quotes = '""'

pepper_set = set(everything_string + everything_string.upper() + single_quotes)
pepper_list = []
for char in pepper_set:
    pepper_list.append(char)
pepper_list.sort()

def create_account():
    # take to username creation
    conn = ps.connect(
            host = 'localhost',
            dbname = 'username',
            user = 'username',
            password = 'password',
            port = 5432
        )
    cur = conn.cursor()

    cur.execute("SELECT username FROM user_data")
    username_list = cur.fetchall()
    
    username = input('Create your username: ')
    while (username,) in username_list:
        username = input('This username is already taken, please try again: ')
    print("This username is available!")
    different_passwords = True
    while different_passwords:
        password = input("Create a password: ")
        password_check = input("Re-enter password: ")
        different_passwords = (password != password_check)
        if different_passwords:
            print("Passwords do not match! Password creation will restart!")

    # If here then password is good. Now need to pepper and hash. First we pepper.
        
    h = hashlib.new("SHA256")
    present_string = str(dt.datetime.now())
    seed = int(present_string[0:4] + present_string[5:7] + present_string[8:10] + present_string[11:13] + present_string[14:16] + present_string[17:19]+ present_string[-6:] ) + 12347
    # Obtaining pepper using seed:
    pepper = pepper_list[seed % len(pepper_list)]
    peppered_password = password + pepper
    # Hashing peppered password:
    h.update(peppered_password.encode())
    password_hash = h.hexdigest()
    
    # Now need to add entries to database
    cur.execute("INSERT INTO user_data (username,password) VALUES (%s,%s)",(username, password_hash)) # Update database with new user
    print(f"Account created!")
    cur.execute("SELECT username FROM user_data")
    username_list = cur.fetchall()
    conn.commit()
    return None


def hash_attempt_list(password: str):
    hash_attempt_list = []
    for char in pepper_list:
        loop_h = hashlib.new("SHA256")
        peppered_attempt = password + char
        loop_h.update(peppered_attempt.encode())
        hash_attempt_list.append(loop_h.hexdigest())
    return hash_attempt_list