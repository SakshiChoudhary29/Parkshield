"""PARKSHIELD admin login prototype using Tkinter and MySQL."""
import tkinter as tk
from tkinter import messagebox


def main():
    root = tk.Tk()
    root.title("PARKSHIELD | Admin Login")
    root.geometry("460x370")
    root.minsize(360, 330)
    root.configure(bg="#f7f5fc")

    tk.Label(root, text="PARKSHIELD", bg="#f7f5fc", fg="#5639a8",
             font=("Arial", 27, "bold")).pack(pady=(30, 4))
    tk.Label(root, text="Smart Parking Management System", bg="#f7f5fc",
             fg="#735c7c", font=("Arial", 11)).pack()
    tk.Label(root, text="Admin Login", bg="#f7f5fc", fg="#25314c",
             font=("Arial", 16, "bold")).pack(pady=(20, 12))

    form = tk.Frame(root, bg="#f7f5fc")
    form.pack(fill="x", padx=55)
    tk.Label(form, text="Username", bg="#f7f5fc", anchor="w").pack(fill="x")
    username = tk.Entry(form, font=("Arial", 12))
    username.pack(fill="x", pady=(3, 10))
    tk.Label(form, text="Password", bg="#f7f5fc", anchor="w").pack(fill="x")
    password = tk.Entry(form, show="*", font=("Arial", 12))
    password.pack(fill="x", pady=(3, 16))

    def login():
        name = username.get().strip()
        secret = password.get()
        if not 3 <= len(name) <= 50 or not secret:
            messagebox.showwarning("Invalid input", "Enter a username and password.", parent=root)
            return
        conn = None
        try:
            from auth import authenticate
            from db import connect_db
            conn = connect_db()
            success = authenticate(conn, name, secret)
        except Exception as exc:
            # Do not expose server details or credentials inside the user-facing dialog.
            print(f"Login error ({type(exc).__name__}); check database configuration and setup.")
            messagebox.showerror("Connection error", "Unable to verify login. Check database setup.", parent=root)
            return
        finally:
            password.delete(0, tk.END)
            if conn is not None:
                conn.close()
        if success:
            messagebox.showinfo("Login", "Admin login successful.", parent=root)
            # Future parking management screens can be opened here.
        else:
            messagebox.showerror("Login", "Invalid username or password.", parent=root)

    tk.Button(form, text="Log in", command=login, bg="#5639a8", fg="white",
              activebackground="#48308b", activeforeground="white",
              font=("Arial", 12, "bold"), pady=8).pack(fill="x")
    password.bind("<Return>", lambda event: login())
    username.focus_set()
    root.mainloop()


if __name__ == "__main__":
    main()
