import tkinter as tk
from tkinter import ttk, messagebox
import database
from mysql.connector import Error

class RegistrationPage(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent)
        self.controller = controller
        
        # Title
        label = tk.Label(self, text="Group Member Registration", font=("Helvetica", 18, "bold"))
        label.pack(pady=20)
        
        form_frame = tk.Frame(self)
        form_frame.pack(pady=10)
        
        # Input Fields
        tk.Label(form_frame, text="Member Name:").grid(row=0, column=0, sticky="e", pady=5)
        self.name_entry = tk.Entry(form_frame, width=30)
        self.name_entry.grid(row=0, column=1, pady=5)
        
        tk.Label(form_frame, text="Registration Number:").grid(row=1, column=0, sticky="e", pady=5)
        self.reg_entry = tk.Entry(form_frame, width=30)
        self.reg_entry.grid(row=1, column=1, pady=5)
        
        tk.Label(form_frame, text="Course / Role:").grid(row=2, column=0, sticky="e", pady=5)
        self.role_entry = tk.Entry(form_frame, width=30)
        self.role_entry.grid(row=2, column=1, pady=5)
        
        # Buttons
        btn_frame = tk.Frame(self)
        btn_frame.pack(pady=20)
        
        register_btn = tk.Button(btn_frame, text="Register", command=self.register_member, bg="#4CAF50", fg="white", width=15)
        register_btn.grid(row=0, column=0, padx=10)
        
        proceed_btn = tk.Button(btn_frame, text="Proceed to Main CRUD Page", command=lambda: controller.show_frame("CRUDPage"), bg="#2196F3", fg="white")
        proceed_btn.grid(row=0, column=1, padx=10)

    def register_member(self):
        name = self.name_entry.get()
        reg = self.reg_entry.get()
        role = self.role_entry.get()
        
        if not name or not reg or not role:
            messagebox.showerror("Error", "All fields are required!")
            return
            
        conn = database.get_nibs_connection()
        if conn:
            try:
                cursor = conn.cursor()
                query = "INSERT INTO group_members (member_name, registration_number, course_role) VALUES (%s, %s, %s)"
                cursor.execute(query, (name, reg, role))
                conn.commit()
                messagebox.showinfo("Success", f"Member {name} registered successfully!")
                self.clear_fields()
            except Error as e:
                messagebox.showerror("Database Error", f"Failed to register: {e}")
            finally:
                conn.close()
        else:
            messagebox.showerror("Error", "Database connection failed. Is XAMPP MySQL running?")

    def clear_fields(self):
        self.name_entry.delete(0, tk.END)
        self.reg_entry.delete(0, tk.END)
        self.role_entry.delete(0, tk.END)

class CRUDPage(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent)
        self.controller = controller
        
        label = tk.Label(self, text="Main CRUD Data Management", font=("Helvetica", 18, "bold"))
        label.pack(pady=20)
        
        # Form Container
        form_frame = tk.Frame(self)
        form_frame.pack(pady=10)
        
        # Student Inputs
        tk.Label(form_frame, text="Student Name:").grid(row=0, column=0, sticky="e", pady=5)
        self.student_name = tk.Entry(form_frame, width=30)
        self.student_name.grid(row=0, column=1, pady=5)
        
        tk.Label(form_frame, text="Admission Number:").grid(row=1, column=0, sticky="e", pady=5)
        self.admission_no = tk.Entry(form_frame, width=30)
        self.admission_no.grid(row=1, column=1, pady=5)
        
        tk.Label(form_frame, text="Course:").grid(row=2, column=0, sticky="e", pady=5)
        self.course = tk.Entry(form_frame, width=30)
        self.course.grid(row=2, column=1, pady=5)
        
        tk.Label(form_frame, text="Email:").grid(row=3, column=0, sticky="e", pady=5)
        self.email = tk.Entry(form_frame, width=30)
        self.email.grid(row=3, column=1, pady=5)
        
        # CRUD Buttons
        btn_frame = tk.Frame(self)
        btn_frame.pack(pady=10)
        
        tk.Button(btn_frame, text="Insert", command=self.insert_record, width=10).grid(row=0, column=0, padx=5)
        tk.Button(btn_frame, text="Update", command=self.update_record, width=10).grid(row=0, column=1, padx=5)
        tk.Button(btn_frame, text="Delete", command=self.delete_record, width=10, bg="#f44336", fg="white").grid(row=0, column=2, padx=5)
        tk.Button(btn_frame, text="View All", command=self.load_records, width=10).grid(row=0, column=3, padx=5)
        
        # Treeview for Data
        tree_frame = tk.Frame(self)
        tree_frame.pack(pady=10, fill="both", expand=True)
        
        self.tree = ttk.Treeview(tree_frame, columns=("ID", "Name", "Admission", "Course", "Email"), show="headings")
        self.tree.heading("ID", text="ID")
        self.tree.heading("Name", text="Student Name")
        self.tree.heading("Admission", text="Admission #")
        self.tree.heading("Course", text="Course")
        self.tree.heading("Email", text="Email")
        
        self.tree.column("ID", width=50)
        self.tree.bind("<<TreeviewSelect>>", self.on_tree_select)
        self.tree.pack(fill="both", expand=True)
        
        # Navigation
        tk.Button(self, text="Back to Registration", command=lambda: controller.show_frame("RegistrationPage")).pack(pady=10)
        
        self.selected_id = None
        self.load_records()

    def insert_record(self):
        vals = (self.student_name.get(), self.admission_no.get(), self.course.get(), self.email.get())
        if any(not v for v in vals):
            messagebox.showerror("Error", "All fields are required!")
            return
            
        conn = database.get_nibs_connection()
        if conn:
            try:
                cursor = conn.cursor()
                query = "INSERT INTO main_records (student_name, admission_number, course, email) VALUES (%s, %s, %s, %s)"
                cursor.execute(query, vals)
                conn.commit()
                messagebox.showinfo("Success", "Record inserted successfully!")
                self.clear_form()
                self.load_records()
            except Error as e:
                messagebox.showerror("Error", f"Insert failed: {e}")
            finally:
                conn.close()

    def load_records(self):
        # Clear current tree
        for item in self.tree.get_children():
            self.tree.delete(item)
            
        conn = database.get_nibs_connection()
        if conn:
            try:
                cursor = conn.cursor()
                cursor.execute("SELECT * FROM main_records")
                rows = cursor.fetchall()
                for row in rows:
                    self.tree.insert("", tk.END, values=row)
            except Error as e:
                print(f"Fetch failed: {e}")
            finally:
                conn.close()

    def on_tree_select(self, event):
        selected_item = self.tree.focus()
        if not selected_item:
            return
        data = self.tree.item(selected_item)["values"]
        self.selected_id = data[0]
        self.clear_form()
        self.student_name.insert(0, data[1])
        self.admission_no.insert(0, data[2])
        self.course.insert(0, data[3])
        self.email.insert(0, data[4])

    def update_record(self):
        if not self.selected_id:
            messagebox.showwarning("Warning", "Select a record to update")
            return
            
        vals = (self.student_name.get(), self.admission_no.get(), self.course.get(), self.email.get(), self.selected_id)
        conn = database.get_nibs_connection()
        if conn:
            try:
                cursor = conn.cursor()
                query = "UPDATE main_records SET student_name=%s, admission_number=%s, course=%s, email=%s WHERE record_id=%s"
                cursor.execute(query, vals)
                conn.commit()
                messagebox.showinfo("Success", "Record updated!")
                self.load_records()
            except Error as e:
                messagebox.showerror("Error", f"Update failed: {e}")
            finally:
                conn.close()

    def delete_record(self):
        if not self.selected_id:
            messagebox.showwarning("Warning", "Select a record to delete")
            return
            
        if messagebox.askyesno("Confirm", "Are you sure you want to delete this record?"):
            conn = database.get_nibs_connection()
            if conn:
                try:
                    cursor = conn.cursor()
                    cursor.execute("DELETE FROM main_records WHERE record_id=%s", (self.selected_id,))
                    conn.commit()
                    messagebox.showinfo("Success", "Record deleted")
                    self.clear_form()
                    self.load_records()
                except Error as e:
                    messagebox.showerror("Error", f"Delete failed: {e}")
                finally:
                    conn.close()

    def clear_form(self):
        self.student_name.delete(0, tk.END)
        self.admission_no.delete(0, tk.END)
        self.course.delete(0, tk.END)
        self.email.delete(0, tk.END)
        self.selected_id = None

class MainApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("NIBS Group Project Management System")
        self.geometry("800x600")
        
        # Core container
        container = tk.Frame(self)
        container.pack(side="top", fill="both", expand=True)
        container.grid_rowconfigure(0, weight=1)
        container.grid_columnconfigure(0, weight=1)
        
        self.frames = {}
        for F in (RegistrationPage, CRUDPage):
            page_name = F.__name__
            frame = F(parent=container, controller=self)
            self.frames[page_name] = frame
            frame.grid(row=0, column=0, sticky="nsew")
            
        self.show_frame("RegistrationPage")
        
    def show_frame(self, page_name):
        frame = self.frames[page_name]
        frame.tkraise()

if __name__ == "__main__":
    # Ensure database is setup
    database.setup_database()
    app = MainApp()
    app.mainloop()
