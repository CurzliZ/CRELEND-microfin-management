class Client:
    def __init__(self, id=None, name='', address='', phone='', email=''):
        self.id = id
        self.name = name
        self.address = address
        self.phone = phone
        self.email = email

class Loan:
    def __init__(self, id=None, client_id=None, amount=0.0, interest_rate=0.0, term_months=0, status='pending'):
        self.id = id
        self.client_id = client_id
        self.amount = amount
        self.interest_rate = interest_rate
        self.term_months = term_months
        self.status = status  # pending, approved, rejected, paid

class Savings:
    def __init__(self, id=None, client_id=None, balance=0.0):
        self.id = id
        self.client_id = client_id
        self.balance = balance

class Transaction:
    def __init__(self, id=None, account_type='', account_id=None, amount=0.0, type='', date=''):
        self.id = id
        self.account_type = account_type  # loan or savings
        self.account_id = account_id
        self.amount = amount
        self.type = type  # deposit, withdrawal, payment
        self.date = date