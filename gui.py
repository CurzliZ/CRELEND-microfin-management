import tkinter as tk
from tkinter import ttk, messagebox
from database import Database
from models import Client, Loan, Savings, Transaction
import datetime

class MicrofinanceApp:
    def __init__(self, root):
        self.db = Database()
        self.root = root
        self.root.title("CRELEND Microfinance Management System")
        self.root.geometry("1000x740")

        self.clients = []
        self.client_dict = {}
        self.selected_client_id = None
        self.selected_loan_id = None
        self.selected_savings_id = None

        self.load_clients_list()
        self.create_header()

        self.notebook = ttk.Notebook(root)
        self.notebook.pack(fill='both', expand=True, padx=10, pady=(0, 10))

        self.create_clients_tab()
        self.create_loans_tab()
        self.create_savings_tab()
        self.create_reports_tab()

    def create_header(self):
        header_frame = ttk.Frame(self.root)
        header_frame.pack(fill='x', padx=10, pady=10)

        logo_canvas = tk.Canvas(header_frame, width=64, height=64, highlightthickness=0, bg='#f0f0f0')
        logo_canvas.create_polygon(10, 54, 25, 20, 38, 40, 52, 12, 54, 14, 40, 46, 25, 26, 12, 52, fill='#1e88e5', outline='#0b60a2')
        logo_canvas.create_text(32, 35, text='C', fill='white', font=('Segoe UI', 24, 'bold'))
        logo_canvas.pack(side='left')

        title_frame = ttk.Frame(header_frame)
        title_frame.pack(side='left', padx=10)

        title_label = ttk.Label(title_frame, text='CRELEND', font=('Segoe UI', 30, 'bold'))
        title_label.pack(anchor='w')

        subtitle_label = ttk.Label(title_frame, text='Microfinance Management System', font=('Segoe UI', 12))
        subtitle_label.pack(anchor='w', pady=(4, 0))

    def load_clients_list(self):
        self.clients = self.db.get_clients()
        self.client_dict = {c.name: c.id for c in self.clients}

    def refresh_clients_comboboxes(self):
        self.load_clients_list()
        values = [c.name for c in self.clients]
        self.loan_client['values'] = values
        self.savings_client['values'] = values

    def refresh_all_lists(self):
        self.load_clients_list()
        self.load_clients()
        self.load_loans()
        self.load_savings()
        self.refresh_clients_comboboxes()

    def create_clients_tab(self):
        tab = ttk.Frame(self.notebook)
        self.notebook.add(tab, text="Clients")

        form_frame = ttk.LabelFrame(tab, text="Client Details")
        form_frame.pack(pady=10, padx=10, fill='x')

        ttk.Label(form_frame, text="Name:").grid(row=0, column=0, sticky='w', padx=5, pady=2)
        self.client_name = ttk.Entry(form_frame)
        self.client_name.grid(row=0, column=1, sticky='ew', padx=5, pady=2)

        ttk.Label(form_frame, text="Address:").grid(row=1, column=0, sticky='w', padx=5, pady=2)
        self.client_address = ttk.Entry(form_frame)
        self.client_address.grid(row=1, column=1, sticky='ew', padx=5, pady=2)

        ttk.Label(form_frame, text="Phone:").grid(row=2, column=0, sticky='w', padx=5, pady=2)
        self.client_phone = ttk.Entry(form_frame)
        self.client_phone.grid(row=2, column=1, sticky='ew', padx=5, pady=2)

        ttk.Label(form_frame, text="Email:").grid(row=3, column=0, sticky='w', padx=5, pady=2)
        self.client_email = ttk.Entry(form_frame)
        self.client_email.grid(row=3, column=1, sticky='ew', padx=5, pady=2)

        button_bar = ttk.Frame(form_frame)
        button_bar.grid(row=4, column=0, columnspan=2, pady=10)

        ttk.Button(button_bar, text="Add Client", command=self.add_client).pack(side='left', padx=5)
        self.client_update_button = ttk.Button(button_bar, text="Update Client", command=self.update_client)
        self.client_update_button.pack(side='left', padx=5)
        self.client_update_button.state(['disabled'])

        form_frame.columnconfigure(1, weight=1)

        list_frame = ttk.Frame(tab)
        list_frame.pack(fill='both', expand=True, padx=10, pady=10)

        list_action_bar = ttk.Frame(list_frame)
        list_action_bar.pack(fill='x', pady=5)

        ttk.Button(list_action_bar, text="Refresh", command=self.load_clients).pack(side='left', padx=3)
        ttk.Button(list_action_bar, text="Edit Selected", command=self.select_client_for_edit).pack(side='left', padx=3)
        ttk.Button(list_action_bar, text="Delete Selected", command=self.delete_selected_client).pack(side='left', padx=3)
        ttk.Button(list_action_bar, text="Delete All", command=self.delete_all_clients).pack(side='left', padx=3)

        tree_frame = ttk.Frame(list_frame)
        tree_frame.pack(fill='both', expand=True)

        self.clients_tree = ttk.Treeview(tree_frame, columns=('ID', 'Name', 'Address', 'Phone', 'Email'), show='headings')
        self.clients_tree.heading('ID', text='ID')
        self.clients_tree.heading('Name', text='Name')
        self.clients_tree.heading('Address', text='Address')
        self.clients_tree.heading('Phone', text='Phone')
        self.clients_tree.heading('Email', text='Email')
        self.clients_tree.bind('<<TreeviewSelect>>', self.on_client_select)

        scrollbar = ttk.Scrollbar(tree_frame, orient="vertical", command=self.clients_tree.yview)
        self.clients_tree.configure(yscrollcommand=scrollbar.set)

        self.clients_tree.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        self.load_clients()

    def on_client_select(self, event):
        selected = self.clients_tree.selection()
        if not selected:
            return
        values = self.clients_tree.item(selected[0])['values']
        self.selected_client_id = values[0]
        self.client_name.delete(0, tk.END)
        self.client_address.delete(0, tk.END)
        self.client_phone.delete(0, tk.END)
        self.client_email.delete(0, tk.END)
        self.client_name.insert(0, values[1])
        self.client_address.insert(0, values[2])
        self.client_phone.insert(0, values[3])
        self.client_email.insert(0, values[4])
        self.client_update_button.state(['!disabled'])

    def select_client_for_edit(self):
        selected = self.clients_tree.selection()
        if not selected:
            messagebox.showwarning("Select client", "Please select a client to edit.")
            return
        self.on_client_select(None)

    def add_client(self):
        name = self.client_name.get().strip()
        if not name:
            messagebox.showerror("Error", "Name is required")
            return
        client = Client(name=name, address=self.client_address.get().strip(), phone=self.client_phone.get().strip(), email=self.client_email.get().strip())
        self.db.add_client(client)
        self.refresh_all_lists()
        self.clear_client_form()

    def update_client(self):
        if not self.selected_client_id:
            messagebox.showwarning("No selection", "Select a client before updating.")
            return
        client = Client(id=self.selected_client_id,
                        name=self.client_name.get().strip(),
                        address=self.client_address.get().strip(),
                        phone=self.client_phone.get().strip(),
                        email=self.client_email.get().strip())
        self.db.update_client(client)
        self.refresh_all_lists()
        self.clear_client_form()
        self.selected_client_id = None
        self.client_update_button.state(['disabled'])

    def delete_selected_client(self):
        selected = self.clients_tree.selection()
        if not selected:
            messagebox.showwarning("Select client", "Please select a client to delete.")
            return
        client_id = self.clients_tree.item(selected[0])['values'][0]
        if messagebox.askyesno("Delete client", "Delete selected client and associated loans/savings?"):
            self.db.delete_client(client_id)
            self.refresh_all_lists()
            self.clear_client_form()
            self.selected_client_id = None
            self.client_update_button.state(['disabled'])

    def delete_all_clients(self):
        if messagebox.askyesno("Delete all clients", "Delete all clients and all associated loans and savings records?"):
            self.db.delete_all_clients()
            self.refresh_all_lists()
            self.clear_client_form()
            self.selected_client_id = None
            self.client_update_button.state(['disabled'])

    def clear_client_form(self):
        self.client_name.delete(0, tk.END)
        self.client_address.delete(0, tk.END)
        self.client_phone.delete(0, tk.END)
        self.client_email.delete(0, tk.END)
        self.selected_client_id = None
        self.client_update_button.state(['disabled'])

    def load_clients(self):
        for row in self.clients_tree.get_children():
            self.clients_tree.delete(row)
        clients = self.db.get_clients()
        for client in clients:
            self.clients_tree.insert('', tk.END, values=(client.id, client.name, client.address, client.phone, client.email))

    def create_loans_tab(self):
        tab = ttk.Frame(self.notebook)
        self.notebook.add(tab, text="Loans")

        form_frame = ttk.LabelFrame(tab, text="Loan Details")
        form_frame.pack(pady=10, padx=10, fill='x')

        ttk.Label(form_frame, text="Client:").grid(row=0, column=0, sticky='w', padx=5, pady=2)
        self.loan_client = ttk.Combobox(form_frame, values=[c.name for c in self.clients])
        self.loan_client.grid(row=0, column=1, sticky='ew', padx=5, pady=2)

        ttk.Label(form_frame, text="Amount:").grid(row=1, column=0, sticky='w', padx=5, pady=2)
        self.loan_amount = ttk.Entry(form_frame)
        self.loan_amount.grid(row=1, column=1, sticky='ew', padx=5, pady=2)

        ttk.Label(form_frame, text="Interest Rate (%):").grid(row=2, column=0, sticky='w', padx=5, pady=2)
        self.loan_rate = ttk.Entry(form_frame)
        self.loan_rate.grid(row=2, column=1, sticky='ew', padx=5, pady=2)

        ttk.Label(form_frame, text="Term (Months):").grid(row=3, column=0, sticky='w', padx=5, pady=2)
        self.loan_term = ttk.Entry(form_frame)
        self.loan_term.grid(row=3, column=1, sticky='ew', padx=5, pady=2)

        ttk.Label(form_frame, text="Status:").grid(row=4, column=0, sticky='w', padx=5, pady=2)
        self.loan_status = ttk.Combobox(form_frame, values=['pending', 'approved', 'rejected', 'paid'])
        self.loan_status.grid(row=4, column=1, sticky='ew', padx=5, pady=2)
        self.loan_status.set('pending')

        button_bar = ttk.Frame(form_frame)
        button_bar.grid(row=5, column=0, columnspan=2, pady=10)

        ttk.Button(button_bar, text="Apply Loan", command=self.add_loan).pack(side='left', padx=5)
        self.loan_update_button = ttk.Button(button_bar, text="Update Loan", command=self.update_loan)
        self.loan_update_button.pack(side='left', padx=5)
        self.loan_update_button.state(['disabled'])

        form_frame.columnconfigure(1, weight=1)

        list_frame = ttk.Frame(tab)
        list_frame.pack(fill='both', expand=True, padx=10, pady=10)

        list_action_bar = ttk.Frame(list_frame)
        list_action_bar.pack(fill='x', pady=5)

        ttk.Button(list_action_bar, text="Refresh", command=self.load_loans).pack(side='left', padx=3)
        ttk.Button(list_action_bar, text="Edit Selected", command=self.select_loan_for_edit).pack(side='left', padx=3)
        ttk.Button(list_action_bar, text="Delete Selected", command=self.delete_selected_loan).pack(side='left', padx=3)
        ttk.Button(list_action_bar, text="Delete All", command=self.delete_all_loans).pack(side='left', padx=3)

        tree_frame = ttk.Frame(list_frame)
        tree_frame.pack(fill='both', expand=True)

        self.loans_tree = ttk.Treeview(tree_frame, columns=('ID', 'Client Name', 'Amount', 'Rate', 'Term', 'Status'), show='headings')
        self.loans_tree.heading('ID', text='ID')
        self.loans_tree.heading('Client Name', text='Client Name')
        self.loans_tree.heading('Amount', text='Amount')
        self.loans_tree.heading('Rate', text='Rate (%)')
        self.loans_tree.heading('Term', text='Term (Months)')
        self.loans_tree.heading('Status', text='Status')
        self.loans_tree.bind('<<TreeviewSelect>>', self.on_loan_select)

        scrollbar = ttk.Scrollbar(tree_frame, orient="vertical", command=self.loans_tree.yview)
        self.loans_tree.configure(yscrollcommand=scrollbar.set)

        self.loans_tree.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        self.load_loans()

    def on_loan_select(self, event):
        selected = self.loans_tree.selection()
        if not selected:
            return
        values = self.loans_tree.item(selected[0])['values']
        self.selected_loan_id = values[0]
        self.loan_client.set(values[1])
        self.loan_amount.delete(0, tk.END)
        self.loan_amount.insert(0, values[2])
        self.loan_rate.delete(0, tk.END)
        self.loan_rate.insert(0, values[3])
        self.loan_term.delete(0, tk.END)
        self.loan_term.insert(0, values[4])
        self.loan_status.set(values[5])
        self.loan_update_button.state(['!disabled'])

    def select_loan_for_edit(self):
        selected = self.loans_tree.selection()
        if not selected:
            messagebox.showwarning("Select loan", "Please select a loan to edit.")
            return
        self.on_loan_select(None)

    def add_loan(self):
        client_name = self.loan_client.get()
        if not client_name or client_name not in self.client_dict:
            messagebox.showerror("Error", "Select a valid client")
            return
        client_id = self.client_dict[client_name]
        try:
            amount = float(self.loan_amount.get())
            rate = float(self.loan_rate.get())
            term = int(self.loan_term.get())
        except ValueError:
            messagebox.showerror("Error", "Invalid numeric input")
            return
        status = self.loan_status.get() if self.loan_status.get() else 'pending'
        loan = Loan(client_id=client_id, amount=amount, interest_rate=rate, term_months=term, status=status)
        self.db.add_loan(loan)
        self.load_loans()
        self.clear_loan_form()

    def update_loan(self):
        if not self.selected_loan_id:
            messagebox.showwarning("No selection", "Select a loan before updating.")
            return
        client_name = self.loan_client.get()
        if not client_name or client_name not in self.client_dict:
            messagebox.showerror("Error", "Select a valid client")
            return
        client_id = self.client_dict[client_name]
        try:
            amount = float(self.loan_amount.get())
            rate = float(self.loan_rate.get())
            term = int(self.loan_term.get())
        except ValueError:
            messagebox.showerror("Error", "Invalid numeric input")
            return
        status = self.loan_status.get() if self.loan_status.get() else 'pending'
        loan = Loan(id=self.selected_loan_id, client_id=client_id, amount=amount, interest_rate=rate, term_months=term, status=status)
        self.db.update_loan(loan)
        self.load_loans()
        self.clear_loan_form()
        self.selected_loan_id = None
        self.loan_update_button.state(['disabled'])

    def delete_selected_loan(self):
        selected = self.loans_tree.selection()
        if not selected:
            messagebox.showwarning("Select loan", "Please select a loan to delete.")
            return
        loan_id = self.loans_tree.item(selected[0])['values'][0]
        if messagebox.askyesno("Delete loan", "Delete selected loan record?"):
            self.db.delete_loan(loan_id)
            self.load_loans()
            self.clear_loan_form()
            self.selected_loan_id = None
            self.loan_update_button.state(['disabled'])

    def delete_all_loans(self):
        if messagebox.askyesno("Delete all loans", "Delete all loan records?"):
            self.db.delete_all_loans()
            self.load_loans()
            self.clear_loan_form()
            self.selected_loan_id = None
            self.loan_update_button.state(['disabled'])

    def clear_loan_form(self):
        self.loan_client.set('')
        self.loan_amount.delete(0, tk.END)
        self.loan_rate.delete(0, tk.END)
        self.loan_term.delete(0, tk.END)
        self.loan_status.set('pending')
        self.selected_loan_id = None
        self.loan_update_button.state(['disabled'])

    def load_loans(self):
        for row in self.loans_tree.get_children():
            self.loans_tree.delete(row)
        loans = self.db.get_loans_with_names()
        for loan in loans:
            self.loans_tree.insert('', tk.END, values=loan)

    def create_savings_tab(self):
        tab = ttk.Frame(self.notebook)
        self.notebook.add(tab, text="Savings")

        form_frame = ttk.LabelFrame(tab, text="Savings Details")
        form_frame.pack(pady=10, padx=10, fill='x')

        ttk.Label(form_frame, text="Client:").grid(row=0, column=0, sticky='w', padx=5, pady=2)
        self.savings_client = ttk.Combobox(form_frame, values=[c.name for c in self.clients])
        self.savings_client.grid(row=0, column=1, sticky='ew', padx=5, pady=2)

        ttk.Label(form_frame, text="Balance:").grid(row=1, column=0, sticky='w', padx=5, pady=2)
        self.savings_balance = ttk.Entry(form_frame)
        self.savings_balance.grid(row=1, column=1, sticky='ew', padx=5, pady=2)

        button_bar = ttk.Frame(form_frame)
        button_bar.grid(row=2, column=0, columnspan=2, pady=10)

        ttk.Button(button_bar, text="Create Savings", command=self.add_savings).pack(side='left', padx=5)
        self.savings_update_button = ttk.Button(button_bar, text="Update Savings", command=self.update_savings)
        self.savings_update_button.pack(side='left', padx=5)
        self.savings_update_button.state(['disabled'])

        form_frame.columnconfigure(1, weight=1)

        list_frame = ttk.Frame(tab)
        list_frame.pack(fill='both', expand=True, padx=10, pady=10)

        list_action_bar = ttk.Frame(list_frame)
        list_action_bar.pack(fill='x', pady=5)

        ttk.Button(list_action_bar, text="Refresh", command=self.load_savings).pack(side='left', padx=3)
        ttk.Button(list_action_bar, text="Edit Selected", command=self.select_savings_for_edit).pack(side='left', padx=3)
        ttk.Button(list_action_bar, text="Delete Selected", command=self.delete_selected_savings).pack(side='left', padx=3)
        ttk.Button(list_action_bar, text="Delete All", command=self.delete_all_savings).pack(side='left', padx=3)

        tree_frame = ttk.Frame(list_frame)
        tree_frame.pack(fill='both', expand=True)

        self.savings_tree = ttk.Treeview(tree_frame, columns=('ID', 'Client Name', 'Balance'), show='headings')
        self.savings_tree.heading('ID', text='ID')
        self.savings_tree.heading('Client Name', text='Client Name')
        self.savings_tree.heading('Balance', text='Balance')
        self.savings_tree.bind('<<TreeviewSelect>>', self.on_savings_select)

        scrollbar = ttk.Scrollbar(tree_frame, orient="vertical", command=self.savings_tree.yview)
        self.savings_tree.configure(yscrollcommand=scrollbar.set)

        self.savings_tree.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        self.load_savings()

    def on_savings_select(self, event):
        selected = self.savings_tree.selection()
        if not selected:
            return
        values = self.savings_tree.item(selected[0])['values']
        self.selected_savings_id = values[0]
        self.savings_client.set(values[1])
        self.savings_balance.delete(0, tk.END)
        self.savings_balance.insert(0, values[2])
        self.savings_update_button.state(['!disabled'])

    def select_savings_for_edit(self):
        selected = self.savings_tree.selection()
        if not selected:
            messagebox.showwarning("Select savings", "Please select a savings record to edit.")
            return
        self.on_savings_select(None)

    def add_savings(self):
        client_name = self.savings_client.get()
        if not client_name or client_name not in self.client_dict:
            messagebox.showerror("Error", "Select a valid client")
            return
        client_id = self.client_dict[client_name]
        try:
            balance = float(self.savings_balance.get())
        except ValueError:
            messagebox.showerror("Error", "Invalid balance")
            return
        savings = Savings(client_id=client_id, balance=balance)
        self.db.add_savings(savings)
        self.load_savings()
        self.clear_savings_form()

    def update_savings(self):
        if not self.selected_savings_id:
            messagebox.showwarning("No selection", "Select a savings record before updating.")
            return
        client_name = self.savings_client.get()
        if not client_name or client_name not in self.client_dict:
            messagebox.showerror("Error", "Select a valid client")
            return
        client_id = self.client_dict[client_name]
        try:
            balance = float(self.savings_balance.get())
        except ValueError:
            messagebox.showerror("Error", "Invalid balance")
            return
        savings = Savings(id=self.selected_savings_id, client_id=client_id, balance=balance)
        self.db.update_savings(savings)
        self.load_savings()
        self.clear_savings_form()
        self.selected_savings_id = None
        self.savings_update_button.state(['disabled'])

    def delete_selected_savings(self):
        selected = self.savings_tree.selection()
        if not selected:
            messagebox.showwarning("Select savings", "Please select a savings record to delete.")
            return
        savings_id = self.savings_tree.item(selected[0])['values'][0]
        if messagebox.askyesno("Delete savings", "Delete selected savings record?"):
            self.db.delete_savings(savings_id)
            self.load_savings()
            self.clear_savings_form()
            self.selected_savings_id = None
            self.savings_update_button.state(['disabled'])

    def delete_all_savings(self):
        if messagebox.askyesno("Delete all savings", "Delete all savings records?"):
            self.db.delete_all_savings()
            self.load_savings()
            self.clear_savings_form()
            self.selected_savings_id = None
            self.savings_update_button.state(['disabled'])

    def clear_savings_form(self):
        self.savings_client.set('')
        self.savings_balance.delete(0, tk.END)
        self.selected_savings_id = None
        self.savings_update_button.state(['disabled'])

    def load_savings(self):
        for row in self.savings_tree.get_children():
            self.savings_tree.delete(row)
        savings = self.db.get_savings_with_names()
        for s in savings:
            self.savings_tree.insert('', tk.END, values=s)

    def create_reports_tab(self):
        tab = ttk.Frame(self.notebook)
        self.notebook.add(tab, text="Reports")

        button_frame = ttk.Frame(tab)
        button_frame.pack(pady=10)

        ttk.Button(button_frame, text="Client Report", command=self.client_report).pack(side='left', padx=5)
        ttk.Button(button_frame, text="Loan Report", command=self.loan_report).pack(side='left', padx=5)
        ttk.Button(button_frame, text="Savings Report", command=self.savings_report).pack(side='left', padx=5)

        self.report_text = tk.Text(tab, wrap='word')
        scrollbar = ttk.Scrollbar(tab, command=self.report_text.yview)
        self.report_text.configure(yscrollcommand=scrollbar.set)

        self.report_text.pack(side='left', fill='both', expand=True, padx=10, pady=10)
        scrollbar.pack(side='right', fill='y')

    def client_report(self):
        clients = self.db.get_clients()
        report = "Client Report:\n\n"
        for client in clients:
            report += f"ID: {client.id}, Name: {client.name}, Phone: {client.phone}, Email: {client.email}\n"
        self.report_text.delete(1.0, tk.END)
        self.report_text.insert(tk.END, report)

    def loan_report(self):
        loans = self.db.get_loans_with_names()
        report = "Loan Report:\n\n"
        for loan in loans:
            report += f"ID: {loan[0]}, Client: {loan[1]}, Amount: {loan[2]}, Status: {loan[5]}\n"
        self.report_text.delete(1.0, tk.END)
        self.report_text.insert(tk.END, report)

    def savings_report(self):
        savings = self.db.get_savings_with_names()
        report = "Savings Report:\n\n"
        for s in savings:
            report += f"ID: {s[0]}, Client: {s[1]}, Balance: {s[2]}\n"
        self.report_text.delete(1.0, tk.END)
        self.report_text.insert(tk.END, report)

if __name__ == "__main__":
    root = tk.Tk()
    app = MicrofinanceApp(root)
    root.mainloop()