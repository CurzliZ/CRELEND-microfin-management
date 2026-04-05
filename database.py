import sqlite3
from models import Client, Loan, Savings, Transaction

class Database:
    def __init__(self, db_name='microfinance.db'):
        self.conn = sqlite3.connect(db_name)
        self.create_tables()

    def create_tables(self):
        self.conn.execute('''CREATE TABLE IF NOT EXISTS clients (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            address TEXT,
            phone TEXT,
            email TEXT
        )''')

        self.conn.execute('''CREATE TABLE IF NOT EXISTS loans (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            client_id INTEGER,
            amount REAL,
            interest_rate REAL,
            term_months INTEGER,
            status TEXT,
            FOREIGN KEY (client_id) REFERENCES clients (id)
        )''')

        self.conn.execute('''CREATE TABLE IF NOT EXISTS savings (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            client_id INTEGER,
            balance REAL,
            FOREIGN KEY (client_id) REFERENCES clients (id)
        )''')

        self.conn.execute('''CREATE TABLE IF NOT EXISTS transactions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            account_type TEXT,
            account_id INTEGER,
            amount REAL,
            type TEXT,
            date TEXT
        )''')

        self.conn.commit()

    # Client operations
    def add_client(self, client):
        cursor = self.conn.execute('INSERT INTO clients (name, address, phone, email) VALUES (?, ?, ?, ?)',
                          (client.name, client.address, client.phone, client.email))
        self.conn.commit()
        return cursor.lastrowid

    def get_clients(self):
        cursor = self.conn.execute('SELECT * FROM clients')
        return [Client(*row) for row in cursor.fetchall()]

    def update_client(self, client):
        self.conn.execute('UPDATE clients SET name=?, address=?, phone=?, email=? WHERE id=?',
                          (client.name, client.address, client.phone, client.email, client.id))
        self.conn.commit()

    def delete_client(self, client_id):
        self.conn.execute('DELETE FROM loans WHERE client_id=?', (client_id,))
        self.conn.execute('DELETE FROM savings WHERE client_id=?', (client_id,))
        self.conn.execute('DELETE FROM clients WHERE id=?', (client_id,))
        self.conn.commit()

    def delete_all_clients(self):
        self.conn.execute('DELETE FROM loans')
        self.conn.execute('DELETE FROM savings')
        self.conn.execute('DELETE FROM clients')
        self.conn.commit()

    # Loan operations
    def add_loan(self, loan):
        cursor = self.conn.execute('INSERT INTO loans (client_id, amount, interest_rate, term_months, status) VALUES (?, ?, ?, ?, ?)',
                          (loan.client_id, loan.amount, loan.interest_rate, loan.term_months, loan.status))
        self.conn.commit()
        return cursor.lastrowid

    def get_loans(self):
        cursor = self.conn.execute('SELECT * FROM loans')
        return [Loan(*row) for row in cursor.fetchall()]

    def get_loans_with_names(self):
        cursor = self.conn.execute('''SELECT loans.id, clients.name, loans.amount, loans.interest_rate, loans.term_months, loans.status
                                      FROM loans JOIN clients ON loans.client_id = clients.id''')
        return cursor.fetchall()

    def update_loan(self, loan):
        self.conn.execute('UPDATE loans SET client_id=?, amount=?, interest_rate=?, term_months=?, status=? WHERE id=?',
                          (loan.client_id, loan.amount, loan.interest_rate, loan.term_months, loan.status, loan.id))
        self.conn.commit()

    def delete_loan(self, loan_id):
        self.conn.execute('DELETE FROM loans WHERE id=?', (loan_id,))
        self.conn.commit()

    def delete_all_loans(self):
        self.conn.execute('DELETE FROM loans')
        self.conn.commit()

    # Savings operations
    def add_savings(self, savings):
        cursor = self.conn.execute('INSERT INTO savings (client_id, balance) VALUES (?, ?)',
                          (savings.client_id, savings.balance))
        self.conn.commit()
        return cursor.lastrowid

    def get_savings(self):
        cursor = self.conn.execute('SELECT * FROM savings')
        return [Savings(*row) for row in cursor.fetchall()]

    def get_savings_with_names(self):
        cursor = self.conn.execute('''SELECT savings.id, clients.name, savings.balance
                                      FROM savings JOIN clients ON savings.client_id = clients.id''')
        return cursor.fetchall()

    def update_savings(self, savings):
        self.conn.execute('UPDATE savings SET client_id=?, balance=? WHERE id=?',
                          (savings.client_id, savings.balance, savings.id))
        self.conn.commit()

    def delete_savings(self, savings_id):
        self.conn.execute('DELETE FROM savings WHERE id=?', (savings_id,))
        self.conn.commit()

    def delete_all_savings(self):
        self.conn.execute('DELETE FROM savings')
        self.conn.commit()

    # Transaction operations
    def add_transaction(self, transaction):
        self.conn.execute('INSERT INTO transactions (account_type, account_id, amount, type, date) VALUES (?, ?, ?, ?, ?)',
                          (transaction.account_type, transaction.account_id, transaction.amount, transaction.type, transaction.date))
        self.conn.commit()