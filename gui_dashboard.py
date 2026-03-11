import tkinter as tk
from tkinter import ttk, messagebox
from tkcalendar import DateEntry
import db_utils

# ------------------- Resident Windows -------------------
def open_edit_resident_window(parent, resident_data, refresh_callback):
    win = tk.Toplevel(parent)
    win.title("Edit Resident")
    win.geometry("400x600")
    win.resizable(False, False)

    tk.Label(win, text="Full Name").pack(pady=5)
    name = tk.Entry(win, width=40); name.insert(0, resident_data[2]); name.pack()

    tk.Label(win, text="Age").pack(pady=5)
    age = tk.Entry(win, width=10); age.insert(0, resident_data[3]); age.pack()

    tk.Label(win, text="Gender").pack(pady=5)
    gender = ttk.Combobox(win, values=["Male","Female","Other"], state="readonly", width=15)
    gender.set(resident_data[4]); gender.pack()

    tk.Label(win, text="Birthday").pack(pady=5)
    birthday = DateEntry(win, date_pattern='yyyy-mm-dd', width=37)
    if resident_data[5]:
        birthday.set_date(resident_data[5])
    birthday.pack()

    tk.Label(win, text="Address").pack(pady=5)
    address = tk.Entry(win, width=40); address.insert(0, resident_data[6]); address.pack()

    tk.Label(win, text="Contact Number").pack(pady=5)
    contact = tk.Entry(win, width=40); contact.insert(0, resident_data[7]); contact.pack()

    tk.Label(win, text="Household").pack(pady=5)
    households = db_utils.get_all_households()
    household_combo = ttk.Combobox(win, values=[f"{h[1]} - {h[2]}" for h in households], state="readonly", width=37)
    household_ids = {f"{h[1]} - {h[2]}": h[0] for h in households}
    if resident_data[8]:
        for k,v in household_ids.items():
            if v == resident_data[8]:
                household_combo.set(k)
    household_combo.pack()

    def save_changes():
        try:
            age_val = int(age.get())
        except ValueError:
            messagebox.showerror("Error", "Age must be a number"); return
        household_id = household_ids.get(household_combo.get(), None)
        db_utils.update_resident(resident_data[0], name.get(), age_val, gender.get(),
                                 birthday.get(), address.get(), contact.get(), household_id)
        messagebox.showinfo("Success","Resident updated successfully!")
        refresh_callback(); win.destroy()

    tk.Button(win, text="Save Changes", bg="#4CAF50", fg="white", width=15, command=save_changes).pack(pady=20)

def open_add_resident_window(parent, refresh_callback):
    win = tk.Toplevel(parent)
    win.title("Add Resident")
    win.geometry("400x600")
    win.resizable(False, False)

    tk.Label(win, text="Full Name").pack(pady=5)
    name = tk.Entry(win, width=40); name.pack()

    tk.Label(win, text="Age").pack(pady=5)
    age = tk.Entry(win, width=10); age.pack()

    tk.Label(win, text="Gender").pack(pady=5)
    gender = ttk.Combobox(win, values=["Male","Female","Other"], state="readonly", width=15)
    gender.set("Male"); gender.pack()

    tk.Label(win, text="Birthday").pack(pady=5)
    birthday = DateEntry(win, date_pattern='yyyy-mm-dd', width=37); birthday.pack()

    tk.Label(win, text="Address").pack(pady=5)
    address = tk.Entry(win, width=40); address.pack()

    tk.Label(win, text="Contact Number").pack(pady=5)
    contact = tk.Entry(win, width=40); contact.pack()

    tk.Label(win, text="Household").pack(pady=5)
    households = db_utils.get_all_households()
    household_combo = ttk.Combobox(win, values=[f"{h[1]} - {h[2]}" for h in households], state="readonly", width=37)
    household_ids = {f"{h[1]} - {h[2]}": h[0] for h in households}
    household_combo.pack()

    def add():
        if not name.get():
            messagebox.showerror("Error","Full name required"); return
        try:
            age_val = int(age.get())
        except ValueError:
            messagebox.showerror("Error","Age must be a number"); return
        household_id = household_ids.get(household_combo.get(), None)
        db_utils.add_resident(name.get(), age_val, gender.get(),
                              birthday.get(), address.get(), contact.get(), household_id)
        messagebox.showinfo("Success","Resident added successfully"); win.destroy(); refresh_callback()

    tk.Button(win, text="Save", bg="#2196F3", fg="white", width=15, command=add).pack(pady=20)

# ------------------- Household Windows -------------------
def open_edit_household_window(parent, household_data, refresh_callback):
    win = tk.Toplevel(parent)
    win.title("Edit Household")
    win.geometry("420x420")
    win.resizable(False, False)

    tk.Label(win, text="Household No.").pack(pady=5)
    hh_no = tk.Entry(win, width=40); hh_no.insert(0, household_data[1]); hh_no.pack()

    tk.Label(win, text="House No.").pack(pady=5)
    house_no = tk.Entry(win, width=20); house_no.insert(0, household_data[2]); house_no.pack()

    tk.Label(win, text="Address").pack(pady=5)
    address = tk.Entry(win, width=40); address.insert(0, household_data[3]); address.pack()

    tk.Label(win, text="Head of Family").pack(pady=5)
    head = tk.Entry(win, width=40); head.insert(0, household_data[4]); head.pack()

    tk.Label(win, text="Total Members").pack(pady=5)
    total = tk.Entry(win, width=10); total.insert(0, household_data[5]); total.pack()

    def save_changes():
        try:
            total_val = int(total.get())
        except ValueError:
            messagebox.showerror("Error", "Total members must be a number"); return
        db_utils.update_household(household_data[0], hh_no.get(), house_no.get(), address.get(), head.get(), total_val)
        messagebox.showinfo("Success", "Household updated successfully!")
        refresh_callback(); win.destroy()

    tk.Button(win, text="Save Changes", bg="#4CAF50", fg="white", width=15, command=save_changes).pack(pady=20)

def open_add_household_window(parent, refresh_callback):
    win = tk.Toplevel(parent)
    win.title("Add Household")
    win.geometry("420x420")
    win.resizable(False, False)

    tk.Label(win, text="Household No.").pack(pady=5)
    hh_no = tk.Entry(win, width=40); hh_no.pack()

    tk.Label(win, text="House No.").pack(pady=5)
    house_no = tk.Entry(win, width=20); house_no.pack()

    tk.Label(win, text="Address").pack(pady=5)
    address = tk.Entry(win, width=40); address.pack()

    tk.Label(win, text="Head of Family").pack(pady=5)
    head = tk.Entry(win, width=40); head.pack()

    tk.Label(win, text="Total Members").pack(pady=5)
    total = tk.Entry(win, width=10); total.pack()

    def add():
        if not hh_no.get():
            messagebox.showerror("Error", "Household No. required"); return
        try:
            total_val = int(total.get())
        except ValueError:
            messagebox.showerror("Error", "Total members must be a number"); return
        db_utils.add_household(hh_no.get(), house_no.get(), address.get(), head.get(), total_val)
        messagebox.showinfo("Success", "Household added successfully"); win.destroy(); refresh_callback()

    tk.Button(win, text="Save", bg="#2196F3", fg="white", width=15, command=add).pack(pady=20)

# ------------------- Dashboard -------------------
def open_dashboard(root, username):
    dash = tk.Toplevel(root)
    dash.title("Barangay Profiling Dashboard")
    dash.geometry("1100x620")
    dash.config(bg="#2c3e50")

    header = tk.Label(dash, text=f"Welcome, {username} (Admin)", font=("Arial",16,"bold"), bg="#2c3e50", fg="white")
    header.pack(fill="x")

    main_frame = tk.Frame(dash)
    main_frame.pack(fill="both", expand=True)

    left_frame = tk.Frame(main_frame, bg="#34495e", width=220)
    left_frame.pack(side="left", fill="y")
    right_frame = tk.Frame(main_frame)
    right_frame.pack(side="right", fill="both", expand=True)

    residents_widgets = {}
    households_widgets = {}

    # ------------------- Residents View -------------------
    def show_residents_view():
        for w in right_frame.winfo_children():
            w.destroy()

        total_label = tk.Label(right_frame, text="", font=("Arial",16,"bold"), bg="#2c3e50", fg="white")
        total_label.pack(fill="x", pady=(6,2))

        cols = ("ID", "Household No", "Full Name", "Age", "Gender", "Birthday", "Address", "Contact")
        tree = ttk.Treeview(right_frame, columns=cols, show="headings")
        for col in cols:
            tree.heading(col, text=col)
            tree.column(col, width=140 if col not in ["Address","Household No"] else 200)
        tree.pack(fill="both", expand=True, padx=8, pady=6)

        btn_frame = tk.Frame(right_frame); btn_frame.pack(pady=8)
        tk.Button(btn_frame, text="Add Resident", bg="#2196F3", fg="white", width=15,
                  command=lambda: open_add_resident_window(dash, refresh_residents)).grid(row=0,column=0,padx=8)
        tk.Button(btn_frame, text="Edit Selected", bg="#FF9800", fg="white", width=15,
                  command=lambda: edit_selected_resident(tree)).grid(row=0,column=1,padx=8)
        tk.Button(btn_frame, text="Delete Selected", bg="#e53935", fg="white", width=15,
                  command=lambda: delete_selected_resident(tree)).grid(row=0,column=2,padx=8)

        def refresh_residents():
            for item in tree.get_children(): tree.delete(item)
            data = db_utils.get_all_residents()
            for row in data: tree.insert("", "end", values=(row[0], row[1], row[2], row[3], row[4], row[5], row[6], row[7]))
            total_label.config(text=f"Total Residents: {len(data)}")

        def delete_selected_resident(treeview):
            selected = treeview.selection()
            if not selected: messagebox.showerror("Error","Select a resident"); return
            resident = treeview.item(selected[0])["values"]
            if messagebox.askyesno("Confirm Delete", f"Delete resident '{resident[2]}'?"):
                db_utils.delete_resident(resident[0])
                refresh_residents(); messagebox.showinfo("Deleted","Resident removed.")

        def edit_selected_resident(treeview):
            selected = treeview.selection()
            if not selected: messagebox.showerror("Error","Select a resident"); return
            resident_data = treeview.item(selected[0])["values"]
            household_id = None
            for r in db_utils.get_all_residents():
                if r[0] == resident_data[0]: household_id = r[8]
            open_edit_resident_window(dash, list(resident_data)+[household_id], refresh_residents)

        residents_widgets['tree'] = tree
        residents_widgets['refresh'] = refresh_residents
        refresh_residents()

    # ------------------- Households View -------------------
    def show_households_view():
        for w in right_frame.winfo_children(): w.destroy()
        total_label = tk.Label(right_frame, text="", font=("Arial",16,"bold"), bg="#2c3e50", fg="white"); total_label.pack(fill="x", pady=(6,2))
        cols = ("ID","Household No","House No","Address","Head of Family","Total Members")
        tree = ttk.Treeview(right_frame, columns=cols, show="headings")
        for col in cols: tree.heading(col,text=col); tree.column(col,width=160 if col!="Address" else 260)
        tree.pack(fill="both", expand=True, padx=8, pady=6)
        btn_frame = tk.Frame(right_frame); btn_frame.pack(pady=8)
        tk.Button(btn_frame, text="Add Household", bg="#2196F3", fg="white", width=15,
                  command=lambda: open_add_household_window(dash, refresh_households)).grid(row=0,column=0,padx=8)
        tk.Button(btn_frame, text="Edit Selected", bg="#FF9800", fg="white", width=15,
                  command=lambda: edit_selected_household(tree)).grid(row=0,column=1,padx=8)
        tk.Button(btn_frame, text="Delete Selected", bg="#e53935", fg="white", width=15,
                  command=lambda: delete_selected_household(tree)).grid(row=0,column=2,padx=8)
        def refresh_households():
            for i in tree.get_children(): tree.delete(i)
            data = db_utils.get_all_households()
            for r in data: tree.insert("", "end", values=r)
            total_label.config(text=f"Total Households: {len(data)}")
        def delete_selected_household(treeview):
            selected = treeview.selection()
            if not selected: messagebox.showerror("Error","Select household"); return
            hh = treeview.item(selected[0])["values"]
            if messagebox.askyesno("Confirm Delete", f"Delete household '{hh[1]}'?"):
                db_utils.delete_household(hh[0]); refresh_households(); messagebox.showinfo("Deleted","Household removed.")
        def edit_selected_household(treeview):
            selected = treeview.selection()
            if not selected: messagebox.showerror("Error","Select household"); return
            hh_data = treeview.item(selected[0])["values"]
            open_edit_household_window(dash, hh_data, refresh_households)
        households_widgets['tree'] = tree; households_widgets['refresh'] = refresh_households
        refresh_households()

    # ------------------- Officials View -------------------
    def show_officials_view():
        for w in right_frame.winfo_children(): w.destroy()

        top_frame = tk.Frame(right_frame); top_frame.pack(fill="x", padx=8, pady=6)
        tk.Label(top_frame, text="Search:").pack(side="left")
        search_entry = tk.Entry(top_frame, width=30); search_entry.pack(side="left", padx=4)
        tk.Button(top_frame, text="Search", command=lambda: refresh_officials(search_entry.get()), bg="#2196F3", fg="white").pack(side="left", padx=4)
        tk.Button(top_frame, text="Clear", command=lambda: [search_entry.delete(0,'end'), refresh_officials()], bg="#e53935", fg="white").pack(side="left", padx=4)

        cols = ("Region","Province","City/Municipality","Barangay","Position","Lastname","Firstname","Middlename","Email Address","Barangay Hall Telno")
        tree_frame = tk.Frame(right_frame); tree_frame.pack(fill="both", expand=True)
        tree = ttk.Treeview(tree_frame, columns=cols, show="headings", height=20)
        for c in cols: tree.heading(c,text=c); tree.column(c,width=140,anchor="center")
        tree.pack(side="left", fill="both", expand=True)
        h_scroll = ttk.Scrollbar(tree_frame, orient="horizontal", command=tree.xview); h_scroll.pack(side="bottom", fill="x")
        tree.configure(xscrollcommand=h_scroll.set)

        def refresh_officials(keyword=""):
            for i in tree.get_children(): tree.delete(i)
            data = db_utils.get_all_officials(keyword)
            for r in data: tree.insert("", "end", values=r[1:])

        refresh_officials()

    # ------------------- Left Panel Buttons -------------------
    tk.Button(left_frame, text="Residents", bg="#2ecc71", fg="white", width=20, height=2, command=show_residents_view).pack(pady=(30,10))
    tk.Button(left_frame, text="Households", bg="#3498db", fg="white", width=20, height=2, command=show_households_view).pack(pady=8)
    tk.Button(left_frame, text="View Barangay Officials", bg="#9b59b6", fg="white", width=20, height=2, command=show_officials_view).pack(pady=8)

    def do_logout(): dash.destroy(); root.deiconify()
    tk.Button(left_frame, text="Logout", bg="#9e9e9e", fg="white", width=20, height=2, command=do_logout).pack(side="bottom", pady=16)

    show_residents_view()