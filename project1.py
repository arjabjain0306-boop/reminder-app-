import tkinter as tk
from tkcalendar import Calendar
from datetime import datetime
import json

# -------- Functions --------
def save_reminder():
    date = cal.get_date()
    reminder_text = reminder_entry.get()

    if reminder_text:
        reminders[date] = reminders.get(date, []) + [reminder_text]
        with open("reminders.json", "w") as f:
            json.dump(reminders, f)
        reminder_entry.delete(0, tk.END)
        show_reminders()
    else:
        result_label.config(text="Please enter a reminder!")

def show_reminders():
    reminders_list.delete(0, tk.END)
    for date, tasks in reminders.items():
        for t in tasks:
            reminders_list.insert(tk.END, f"{date}: {t}")

# -------- Load saved reminders --------
try:
    with open("reminders.json", "r") as f:
        reminders = json.load(f)
except:
    reminders = {}

# -------- GUI --------
root = tk.Tk()
root.title("Calendar & Reminder App")

cal = Calendar(root, selectmode='day', date_pattern='yyyy-mm-dd')
cal.pack(pady=10)

reminder_entry = tk.Entry(root, width=40)
reminder_entry.pack(pady=5)
add_btn = tk.Button(root, text="Add Reminder", command=save_reminder)
add_btn.pack(pady=5)

reminders_list = tk.Listbox(root, width=50)
reminders_list.pack(pady=10)

result_label = tk.Label(root, text="", fg="green")
result_label.pack()

show_reminders()

root.mainloop()
