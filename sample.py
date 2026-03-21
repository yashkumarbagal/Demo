import json
import os
from datetime import datetime, timedelta


def read_json(file):
    if not os.path.exists(file):
        return []
    with open(file, "r") as f:
        return json.load(f)

def write_json(file, data):
    with open(file, "w") as f:
        json.dump(data, f, indent=4)

# ---------- LOGIN SYSTEM ----------

def login():
    username = input("Username: ")
    password = input("Password: ")
    # librarians = read_json("librarian.json")
    # for lib in librarians:
    if username == "librarian" and password == "lib123":
        print("Login successful ✅")
        return True
    print("Invalid login")
    return False

# ---------- BOOK CLASS ----------

class Book:

    # Add book
    def add_book(self):
        books = read_json("books.json")

        book_id = input("Book ID: ")
        title = input("Title: ")
        author = input("Author: ")

        books.append({
            "book_id": book_id,
            "title": title,
            "author": author
        })

        write_json("books.json", books)
        print("Book added ✅")

# ---------- COPY CLASS ----------

class Copy:

    # Add physical copy
    def add_copy(self):
        copies = read_json("copies.json")

        copy_id = input("Copy ID: ")
        book_id = input("Book ID: ")
        rack = input("Rack: ")

        copies.append({
            "copy_id": copy_id,
            "book_id": book_id,
            "rack": rack,
            "status": "available"
        })

        write_json("copies.json", copies)
        print("Copy added ")

# ---------- MEMBER CLASS ----------

class Member:

    # Add member
    def add_member(self):
        members = read_json("members.json")

        member_id = input("Member ID: ")
        name = input("Name: ")

        members.append({
            "member_id": member_id,
            "name": name,
            "paid": True
        })

        write_json("members.json", members)
        print("Member added ")

# ---------- ISSUE SYSTEM ----------

class Issue:

    def issue_book(self):
        member_id = input("Member ID: ")
        book_id = input("Book ID: ")

        members = read_json("members.json")
        copies = read_json("copies.json")
        issues = read_json("issues.json")

        # Check member paid
        valid = False
        for m in members:
            if m["member_id"] == member_id and m["paid"]:
                valid = True

        if not valid:
            print("Member not allowed ")
            return

        # Find available copy
        for c in copies:
            if c["book_id"] == book_id and c["status"] == "available":

                c["status"] = "issued"

                issue_date = datetime.now()
                due_date = issue_date + timedelta(days=7)

                issues.append({
                    "issue_id": len(issues) + 1,
                    "copy_id": c["copy_id"],
                    "member_id": member_id,
                    "issue_date": str(issue_date.date()),
                    "due_date": str(due_date.date()),
                    "return_date": None,
                    "fine": 0
                })

                write_json("copies.json", copies)
                write_json("issues.json", issues)

                print("Book issued ✅")
                return

        print("No copy available ")

# ---------- RETURN SYSTEM ----------

class Return:

    def return_book(self):
        copy_id = input("Enter Copy ID: ")

        issues = read_json("issues.json")
        copies = read_json("copies.json")

        for i in issues:
            if i["copy_id"] == copy_id and i["return_date"] is None:

                due = datetime.strptime(i["due_date"], "%Y-%m-%d")
                today = datetime.now()

                delay = (today - due).days
                fine = 0

                if delay > 0:
                    fine = delay * 5

                i["return_date"] = str(today.date())
                i["fine"] = fine

                # update copy
                for c in copies:
                    if c["copy_id"] == copy_id:
                        c["status"] = "available"

                write_json("issues.json", issues)
                write_json("copies.json", copies)

                print("Returned  Fine =", fine)
                return

        print("Record not found ")

# ---------- REPORTS ----------

class Report:

    def issued_books(self):
        issues = read_json("issues.json")

        print("\nIssued Books:")
        for i in issues:
            if i["return_date"] is None:
                print(i)

    def overdue_books(self):
        issues = read_json("issues.json")
        today = datetime.now()

        print("\nOverdue Books:")
        for i in issues:
            if i["return_date"] is None:
                due = datetime.strptime(i["due_date"], "%Y-%m-%d")
                if today > due:
                    print(i)

# ---------- MAIN MENU ----------

def main():
    if not login():
        return

    while True:
        print("\n===== LIBRARY MENU =====")
        print("1. Add Book")
        print("2. Add Copy")
        print("3. Add Member")
        print("4. Issue Book")
        print("5. Return Book")
        print("6. Show Issued")
        print("7. Show Overdue")
        print("8. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            Book().add_book()
        elif choice == "2":
            Copy().add_copy()
        elif choice == "3":
            Member().add_member()
        elif choice == "4":
            Issue().issue_book()
        elif choice == "5":
            Return().return_book()
        elif choice == "6":
            Report().issued_books()
        elif choice == "7":
            Report().overdue_books()
        elif choice == "8":
            break
        else:
            print("Invalid choice ❌")

# Run
main()

class Search:

    # Check if book is available
    def search_book(self):
        book_id = input("Enter Book ID: ")

        books = read_json("books.json")
        copies = read_json("copies.json")

        # find book
        found = False
        for b in books:
            if b["book_id"] == book_id:
                print("\nBook Found:")
                print(b)
                found = True

        if not found:
            print("Book not found ❌")
            return

        # check copies
        available = 0
        total = 0

        for c in copies:
            if c["book_id"] == book_id:
                total += 1
                if c["status"] == "available":
                    available += 1

        print(f"Total Copies: {total}")
        print(f"Available Copies: {available}")

        if available > 0:
            print("✅ Book is available")
        else:
            print("❌ Book is NOT available")

class Report:

    # 1. Issued books
    def issued_books(self):
        issues = read_json("issues.json")

        print("\nIssued Books:")
        for i in issues:
            if i["return_date"] is None:
                print(i)

    # 2. Overdue books
    def overdue_books(self):
        issues = read_json("issues.json")
        today = datetime.now()

        print("\nOverdue Books:")
        for i in issues:
            if i["return_date"] is None:
                due = datetime.strptime(i["due_date"], "%Y-%m-%d")
                if today > due:
                    print(i)

    # 3. Paid members
    def paid_members(self):
        members = read_json("members.json")

        print("\nPaid Members:")
        for m in members:
            if m["paid"]:
                print(m)

    # 4. Total fine collected
    def total_fine(self):
        issues = read_json("issues.json")

        total = 0
        for i in issues:
            total += i["fine"]

        print("\nTotal Fine Collected =", total)

print("6. Search Book")
print("7. Show Issued")
print("8. Show Overdue")
print("9. Paid Members")
print("10. Total Fine")
print("11. Exit")

choice=input("Enter the choice- ")
if choice == "6":
    Search().search_book()
elif choice == "7":
    Report().issued_books()
elif choice == "8":
    Report().overdue_books()
elif choice == "9":
    Report().paid_members()
elif choice == "10":
    Report().total_fine()