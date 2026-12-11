# Internship Tracker Pro

Two independent deliverables: a browser frontend and a terminal Python program.

## 1. Run the frontend (VS Code)
1. Open the `internship_tracker_pro` folder in VS Code (File > Open Folder).
2. Install the **Live Server** extension (Ritwick Dey).
3. Right-click `index.html` > **Open with Live Server** (or just double-click `index.html`).
4. Needs internet once (CDN libraries: Three.js, GSAP, Chart.js, Lucide).
5. Log in with the demo account `demo@itp.com` / `demo1234`, or sign up.

Data lives in your browser's localStorage. Login is a **demo only, not secure**. Use "Reset demo data" in the user menu to start over.

## 2. Run the Python logic (terminal)
```
cd internship_tracker_pro
python internship_logic.py
```
(Use `python3` on Mac/Linux.) Python 3.8+ only, no installs.

## Python functions explained (for viva)
- `day_offset(days)`: gives a date string that many days from today (used to make sample data).
- `add_internship(...)`: finds the next free id, builds a dictionary and appends it to the list.
- `view_internships(list)`: loops over the list and prints each dictionary as a table row.
- `search_internship(list, keyword)`: joins company + role + location into one lowercase text; keeps items containing the keyword.
- `update_status(list, id, new_status)`: loops to find the id, changes `"status"`, returns True/False.
- `delete_internship(list, id)`: finds the id and removes it from the list, returns True/False.
- `count_internships(list)`: returns `len(list)`.
- `application_statistics(list)`: counts how many have each status; success rate = offers ÷ internships applied to × 100.
- `upcoming_deadlines(list, days)`: for internships still "Interested", computes days left with `datetime.date`; keeps those within the limit (including overdue) sorted by days left.
- `main()`: a `while` loop that shows the menu and calls the functions above.

Concepts used: lists, dictionaries, functions, loops, if/else, strings, `datetime.date`.
