import tkinter as tk
from tkinter import ttk, messagebox
import sqlite3

conn = sqlite3.connect("hospital.db")
cur = conn.cursor()

cur.execute("""
CREATE TABLE IF NOT EXISTS patients(
id INTEGER PRIMARY KEY AUTOINCREMENT,
name TEXT,
age INTEGER,
disease TEXT
)
""")
conn.commit()

def add_patient():
    n=name.get()
    a=age.get()
    d=disease.get()

    cur.execute("INSERT INTO patients(name,age,disease) VALUES(?,?,?)",(n,a,d))
    conn.commit()
    messagebox.showinfo("Success","Patient Added")
    show_patients()

def show_patients():
    for row in tree.get_children():
        tree.delete(row)

    cur.execute("SELECT * FROM patients")
    for row in cur.fetchall():
        tree.insert("",tk.END,values=row)

root=tk.Tk()
root.title("Hospital Management System")
root.geometry("700x500")

tk.Label(root,text="Patient Name").pack()
name=tk.Entry(root)
name.pack()

tk.Label(root,text="Age").pack()
age=tk.Entry(root)
age.pack()

tk.Label(root,text="Disease").pack()
disease=tk.Entry(root)
disease.pack()

tk.Button(root,text="Add Patient",command=add_patient).pack(pady=10)

tree=ttk.Treeview(root,columns=("ID","Name","Age","Disease"),show="headings")
for col in ("ID","Name","Age","Disease"):
    tree.heading(col,text=col)
tree.pack(fill="both",expand=True)

show_patients()
root.mainloop()
