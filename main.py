from database import EventDatabase
from ui import CalendarUI
import tkinter as tk


def main():
    db = EventDatabase()
    root = tk.Tk()
    app = CalendarUI(root, db)
    root.mainloop()
    db.close()

main()