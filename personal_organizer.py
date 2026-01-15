from functools import reduce

#  BASE CLASS (INHERITANCE) 
class Item:
    def __init__(self, title):
        self.title = title


#  USER CLASS 
class User:
    def __init__(self, username, password):
        self.profile = (username, password)   # tuple
        self.tasks = []                       # list
        self.notes = []
        self.contacts = []

#  TASK CLASS 
class Task(Item):
    def __init__(self, title, due_date):
        super().__init__(title)
        self.due_date = due_date
        self.completed = False

#  NOTE CLASS 
class Note(Item):
    def __init__(self, title, content):
        super().__init__(title)
        self.content = content

#  CONTACT CLASS 
class Contact:
    def __init__(self, name, phone, email):
        self.details = {                      # dictionary
            "name": name,
            "phone": phone,
            "email": email
        }

#  TASK FUNCTIONS 
def add_task(user):
    title = input("Enter task title: ")
    date = input("Enter due date: ")
    user.tasks.append(Task(title, date))
    print("Task added")


def view_tasks(user):
    if not user.tasks:
        print("No tasks available")
    for i, t in enumerate(user.tasks):
        print(i + 1, t.title, "-", t.due_date)


def edit_task(user):
    view_tasks(user)
    i = int(input("Task number to edit: ")) - 1
    user.tasks[i].title = input("New title: ")
    user.tasks[i].due_date = input("New date: ")
    print("Task updated")


def delete_task(user):
    view_tasks(user)
    i = int(input("Task number to delete: ")) - 1
    user.tasks.pop(i)
    print("Task deleted")

def sort_tasks(user):
    user.tasks.sort(key=lambda x: x.due_date)   # lambda
    print("Tasks sorted by date")

#  NOTE FUNCTIONS
def add_note(user):
    title = input("Note title: ")
    content = input("Note content: ")
    user.notes.append(Note(title, content))
    print("Note added")

def view_notes(user):
    for i, n in enumerate(user.notes):
        print(i + 1, n.title)

def edit_note(user):
    view_notes(user)
    i = int(input("Note number to edit: ")) - 1
    user.notes[i].content = input("New content: ")
    print("Note updated")

def delete_note(user):
    view_notes(user)
    i = int(input("Note number to delete: ")) - 1
    user.notes.pop(i)
    print("Note deleted")

def search_note(user):
    key = input("Enter keyword: ").lower()
    for n in user.notes:
        if key in n.content.lower():           # string handling
            print(n.title, ":", n.content)

#  CONTACT FUNCTIONS 
def add_contact(user):
    n = input("Name: ")
    p = input("Phone: ")
    e = input("Email: ")
    user.contacts.append(Contact(n, p, e))
    print("Contact added")

def edit_contact(user):
    show_contacts(user)
    i = int(input("Contact number to edit: ")) - 1
    user.contacts[i].details["phone"] = input("New phone: ")
    user.contacts[i].details["email"] = input("New email: ")
    print("Contact updated")

def delete_contact(user):
    show_contacts(user)
    i = int(input("Contact number to delete: ")) - 1
    user.contacts.pop(i)
    print("Contact deleted")

def show_contacts(user):
    names = list(map(lambda c: c.details["name"].title(), user.contacts))  # map
    print("Contacts:", set(names))                                         # set

# REMINDER (COMPLEX NUMBER) 
def set_reminder():
    reminder_offset = 2 + 3j
    print("Reminder set with offset:", reminder_offset)

#  REDUCE FUNCTION 
def count_completed_tasks(user):
    total = reduce(lambda acc, t: acc + (1 if t.completed else 0), user.tasks, 0)
    print("Completed tasks:", total)

#  FILE HANDLING 
def save_data(user):
    with open("data.txt", "w") as f:
        for t in user.tasks:
            f.write(f"T,{t.title},{t.due_date}\n")
        for n in user.notes:
            f.write(f"N,{n.title},{n.content}\n")
        for c in user.contacts:
            f.write(f"C,{c.details['name']},{c.details['phone']},{c.details['email']}\n")
    print("Data saved to file")

def load_data(user):
    try:
        with open("data.txt", "r") as f:
            for line in f:
                d = line.strip().split(",")
                if d[0] == "T":
                    user.tasks.append(Task(d[1], d[2]))
                elif d[0] == "N":
                    user.notes.append(Note(d[1], d[2]))
                elif d[0] == "C":
                    user.contacts.append(Contact(d[1], d[2], d[3]))
        print("Data loaded from file")
    except:
        print("No saved data found")

# MENU 
def menu(user):
    while True:
        print("""
1 Add Task          2 Edit Task        3 Delete Task
4 Add Note          5 Edit Note        6 Delete Note
7 Search Note       8 Add Contact      9 Edit Contact
10 Delete Contact   11 Show Contacts
12 Sort Tasks       13 Set Reminder
14 Save Data        15 Load Data
0 Exit
""")
        ch = input("Enter choice: ")

        if ch == "1": add_task(user)
        elif ch == "2": edit_task(user)
        elif ch == "3": delete_task(user)
        elif ch == "4": add_note(user)
        elif ch == "5": edit_note(user)
        elif ch == "6": delete_note(user)
        elif ch == "7": search_note(user)
        elif ch == "8": add_contact(user)
        elif ch == "9": edit_contact(user)
        elif ch == "10": delete_contact(user)
        elif ch == "11": show_contacts(user)
        elif ch == "12": sort_tasks(user)
        elif ch == "13": set_reminder()
        elif ch == "14": save_data(user)
        elif ch == "15": load_data(user)
        elif ch == "0": break

#  LOGIN 
print("Personal Organizer App")
u = input("Username: ")
p = input("Password: ")

user = User(u, p)
menu(user)
