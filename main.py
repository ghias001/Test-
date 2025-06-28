import tkinter as tk
from tkinter import ttk

class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Pricing and Catalog Automator")
        self.geometry("800x600") # Set a default size

        # Create a Notebook widget (for tabs)
        self.notebook = ttk.Notebook(self)
        self.notebook.pack(expand=True, fill='both')

        # Create placeholder tabs
        self.tab_data_processing = ttk.Frame(self.notebook)
        self.tab_settings = ttk.Frame(self.notebook)
        self.tab_export = ttk.Frame(self.notebook)

        self.notebook.add(self.tab_data_processing, text='Data Processing')
        self.notebook.add(self.tab_settings, text='Settings')
        self.notebook.add(self.tab_export, text='Export')

        # Add placeholder content to tabs
        ttk.Label(self.tab_data_processing, text="Data Processing Tab").pack(padx=10, pady=10)
        ttk.Label(self.tab_settings, text="Settings Tab").pack(padx=10, pady=10)
        ttk.Label(self.tab_export, text="Export Tab").pack(padx=10, pady=10)

if __name__ == "__main__":
    app = App()
    app.mainloop()
