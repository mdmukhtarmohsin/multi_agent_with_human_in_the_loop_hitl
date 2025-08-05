import difflib
import tkinter as tk
from tkinter import ttk, messagebox, filedialog

class VisualDiffViewer:
    def __init__(self, master):
        self.master = master
        self.master.title("Visual Diff Viewer")
        self.create_widgets()

    def create_widgets(self):
        self.frame = ttk.Frame(self.master)
        self.frame.pack(fill=tk.BOTH, expand=True)

        self.load_button = ttk.Button(self.frame, text="Load Files", command=self.load_files)
        self.load_button.pack(pady=10)

        self.text1 = tk.Text(self.frame, wrap=tk.WORD, height=20, width=50)
        self.text1.pack(side=tk.LEFT, padx=5, pady=5)

        self.text2 = tk.Text(self.frame, wrap=tk.WORD, height=20, width=50)
        self.text2.pack(side=tk.RIGHT, padx=5, pady=5)

        self.diff_button = ttk.Button(self.frame, text="Show Diff", command=self.show_diff)
        self.diff_button.pack(pady=10)

    def load_files(self):
        file1_path = filedialog.askopenfilename(title="Select First File")
        file2_path = filedialog.askopenfilename(title="Select Second File")

        if file1_path and file2_path:
            with open(file1_path, 'r') as file1:
                self.text1.delete(1.0, tk.END)
                self.text1.insert(tk.END, file1.read())

            with open(file2_path, 'r') as file2:
                self.text2.delete(1.0, tk.END)
                self.text2.insert(tk.END, file2.read())
        else:
            messagebox.showwarning("File Selection", "Please select both files.")

    def show_diff(self):
        text1_lines = self.text1.get(1.0, tk.END).splitlines()
        text2_lines = self.text2.get(1.0, tk.END).splitlines()

        diff = difflib.unified_diff(text1_lines, text2_lines, lineterm='', fromfile='File 1', tofile='File 2')
        diff_output = '\n'.join(diff)

        if diff_output:
            self.display_diff(diff_output)
        else:
            messagebox.showinfo("No Differences", "The files are identical.")

    def display_diff(self, diff_output):
        diff_window = tk.Toplevel(self.master)
        diff_window.title("Differences")
        diff_text = tk.Text(diff_window, wrap=tk.WORD)
        diff_text.pack(fill=tk.BOTH, expand=True)
        diff_text.insert(tk.END, diff_output)
        diff_text.config(state=tk.DISABLED)

        close_button = ttk.Button(diff_window, text="Close", command=diff_window.destroy)
        close_button.pack(pady=10)

if __name__ == "__main__":
    root = tk.Tk()
    app = VisualDiffViewer(root)
    root.mainloop()