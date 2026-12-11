"""Internship Tracker Pro - core logic (terminal version).
Run with:  python internship_logic.py
Uses only lists, dictionaries, functions, loops and dates. No database, no Flask."""

from datetime import date, timedelta

STATUSES = ["Interested", "Applied", "Interview", "Offer", "Rejected"]


def day_offset(days):
    """Return a date string (YYYY-MM-DD) that is `days` from today."""
    return str(date.today() + timedelta(days=days))


# Sample data: a list of dictionaries (one dictionary = one internship)
internships = [
    {"id": 1, "company": "Google", "role": "Software Intern", "location": "Bengaluru",
     "stipend": 100000, "applied": day_offset(-10), "deadline": day_offset(5), "status": "Applied"},
    {"id": 2, "company": "Microsoft", "role": "Cloud Intern", "location": "Hyderabad",
     "stipend": 80000, "applied": "", "deadline": day_offset(2), "status": "Interested"},
    {"id": 3, "company": "Zomato", "role": "Data Analyst Intern", "location": "Gurugram",
     "stipend": 30000, "applied": day_offset(-20), "deadline": day_offset(-5), "status": "Interview"},
    {"id": 4, "company": "Razorpay", "role": "Backend Intern", "location": "Bengaluru",
     "stipend": 45000, "applied": day_offset(-30), "deadline": day_offset(-15), "status": "Offer"},
    {"id": 5, "company": "Swiggy", "role": "UI/UX Intern", "location": "Remote",
     "stipend": 25000, "applied": day_offset(-25), "deadline": day_offset(-10), "status": "Rejected"},
    {"id": 6, "company": "Freshworks", "role": "Frontend Intern", "location": "Chennai",
     "stipend": 35000, "applied": "", "deadline": day_offset(9), "status": "Interested"},
]


# 1. Add a new internship
def add_internship(internships, company, role, location, stipend, applied, deadline, status="Interested"):
    if status not in STATUSES:
        status = "Interested"
    new_id = 1
    for item in internships:              # find the biggest id so far
        if item["id"] >= new_id:
            new_id = item["id"] + 1
    item = {"id": new_id, "company": company, "role": role, "location": location,
            "stipend": stipend, "applied": applied, "deadline": deadline, "status": status}
    internships.append(item)
    return item


# 2. Show all internships
def view_internships(internships):
    if len(internships) == 0:
        print("No internships saved yet.")
        return
    print(f"{'ID':<4}{'Company':<13}{'Role':<22}{'Location':<12}{'Stipend':<9}{'Deadline':<12}{'Status'}")
    print("-" * 85)
    for item in internships:
        print(f"{item['id']:<4}{item['company']:<13}{item['role']:<22}{item['location']:<12}"
              f"{item['stipend']:<9}{item['deadline']:<12}{item['status']}")


# 3. Search by company, role or location
def search_internship(internships, keyword):
    keyword = keyword.lower().strip()
    results = []
    for item in internships:
        text = (item["company"] + " " + item["role"] + " " + item["location"]).lower()
        if keyword in text:
            results.append(item)
    return results


# 4. Change the status of one internship
def update_status(internships, internship_id, new_status):
    if new_status not in STATUSES:
        return False
    for item in internships:
        if item["id"] == internship_id:
            item["status"] = new_status
            return True
    return False                           # id not found


# 5. Delete one internship
def delete_internship(internships, internship_id):
    for item in internships:
        if item["id"] == internship_id:
            internships.remove(item)
            return True
    return False


# 6. Count all internships
def count_internships(internships):
    return len(internships)


# 7. Dashboard-style statistics
def application_statistics(internships):
    stats = {status: 0 for status in STATUSES}
    for item in internships:
        stats[item["status"]] += 1
    total = len(internships)
    applied_total = total - stats["Interested"]      # internships actually applied to
    if applied_total > 0:
        success_rate = round(stats["Offer"] * 100 / applied_total, 1)
    else:
        success_rate = 0
    stats["Total"] = total
    stats["Success rate %"] = success_rate
    return stats


# 8. Deadlines coming up (only for internships not yet applied to)
def upcoming_deadlines(internships, days=7):
    today = date.today()
    results = []
    for item in internships:
        if item["status"] != "Interested" or item["deadline"] == "":
            continue
        days_left = (date.fromisoformat(item["deadline"]) - today).days
        if days_left <= days:                         # includes overdue (negative)
            results.append({"company": item["company"], "role": item["role"],
                            "deadline": item["deadline"], "days_left": days_left})
    results.sort(key=lambda r: r["days_left"])
    return results


# ---------- Terminal menu ----------
def read_date(message):
    """Keep asking until the user types a valid YYYY-MM-DD date (or leaves it empty)."""
    while True:
        text = input(message).strip()
        if text == "":
            return ""
        try:
            date.fromisoformat(text)
            return text
        except ValueError:
            print("Please use the format YYYY-MM-DD, e.g. 2026-12-31.")


def read_number(message):
    while True:
        text = input(message).strip()
        if text.isdigit():
            return int(text)
        print("Please enter a whole number.")


def choose_status():
    for number, status in enumerate(STATUSES, start=1):
        print(f"  {number}. {status}")
    choice = read_number("Choose status number: ")
    if 1 <= choice <= len(STATUSES):
        return STATUSES[choice - 1]
    return None


def main():
    while True:
        print("\n===== INTERNSHIP TRACKER PRO =====")
        print("1. Add internship\n2. View internships\n3. Search\n4. Update status")
        print("5. Delete\n6. Count\n7. Statistics\n8. Upcoming deadlines\n0. Exit")
        choice = input("Enter choice: ").strip()

        if choice == "1":
            company = input("Company: ").strip()
            role = input("Role: ").strip()
            if company == "" or role == "":
                print("Company and role are required.")
                continue
            location = input("Location: ").strip()
            stipend = read_number("Stipend per month: ")
            applied = read_date("Application date (YYYY-MM-DD, optional): ")
            deadline = read_date("Deadline (YYYY-MM-DD, optional): ")
            item = add_internship(internships, company, role, location, stipend, applied, deadline)
            print("Added with ID", item["id"])
        elif choice == "2":
            view_internships(internships)
        elif choice == "3":
            found = search_internship(internships, input("Search keyword: "))
            view_internships(found) if found else print("No match found.")
        elif choice == "4":
            internship_id = read_number("Internship ID: ")
            status = choose_status()
            if status and update_status(internships, internship_id, status):
                print("Status updated.")
            else:
                print("Could not update (check the ID and status).")
        elif choice == "5":
            internship_id = read_number("Internship ID to delete: ")
            print("Deleted." if delete_internship(internships, internship_id) else "ID not found.")
        elif choice == "6":
            print("Total internships:", count_internships(internships))
        elif choice == "7":
            for name, value in application_statistics(internships).items():
                print(f"{name:<15}: {value}")
        elif choice == "8":
            alerts = upcoming_deadlines(internships)
            if not alerts:
                print("No deadlines in the next 7 days.")
            for a in alerts:
                when = f"OVERDUE by {-a['days_left']} day(s)" if a["days_left"] < 0 else f"{a['days_left']} day(s) left"
                print(f"{a['company']} - {a['role']} | {a['deadline']} | {when}")
        elif choice == "0":
            print("Goodbye!")
            break
        else:
            print("Invalid choice, try again.")


if __name__ == "__main__":
    main()
