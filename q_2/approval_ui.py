import tkinter as tk
from tkinter import messagebox, simpledialog, ttk

class ApprovalUI:
    def __init__(self, master):
        self.master = master
        self.master.title("Approval Workflow")
        self.create_widgets()

    def create_widgets(self):
        # Title Label
        self.title_label = tk.Label(self.master, text="Approval Workflow", font=("Arial", 16))
        self.title_label.pack(pady=10)

        # Code Change Display
        self.code_change_label = tk.Label(self.master, text="Proposed Code Changes:", font=("Arial", 12))
        self.code_change_label.pack(pady=5)

        self.code_change_text = tk.Text(self.master, height=10, width=50)
        self.code_change_text.pack(pady=5)
        self.code_change_text.insert(tk.END, "def example_function():\n    print('Hello World')\n")

        # Approval Buttons
        self.approve_button = tk.Button(self.master, text="Approve", command=self.approve_change, bg="green", fg="white")
        self.approve_button.pack(side=tk.LEFT, padx=20, pady=20)

        self.reject_button = tk.Button(self.master, text="Reject", command=self.reject_change, bg="red", fg="white")
        self.reject_button.pack(side=tk.RIGHT, padx=20, pady=20)

        # Status Label
        self.status_label = tk.Label(self.master, text="", font=("Arial", 10))
        self.status_label.pack(pady=10)

    def approve_change(self):
        # Logic for approving the change
        self.status_label.config(text="Change Approved!", fg="green")
        messagebox.showinfo("Approval", "The code change has been approved.")

    def reject_change(self):
        # Logic for rejecting the change
        self.status_label.config(text="Change Rejected!", fg="red")
        messagebox.showwarning("Rejection", "The code change has been rejected.")

if __name__ == "__main__":
    root = tk.Tk()
    app = ApprovalUI(root)
    root.mainloop()