import os
class AccountBank:
    def __init__(self, name, idcart, mojodi):
        self.name = name
        self.idcart = idcart
        self.mojodi = mojodi

    def show_mojodi(self):
        print(f"\naccount name: {self.name}")
        print(f"your idcart: {self.idcart}")
        print(f"mojodi: {self.mojodi}\n")

    def variz(self, amount):
        self.mojodi += amount
        self.show_mojodi()
        print("loading.")
        print("loading..")
        print("loading...")
        print(f"variz ba movafaghiat anjam shod: {amount}")
        
    def bardasht(self, amount):
        if self.mojodi >= amount:
            self.mojodi -= amount
            self.show_mojodi()
            print("loading.")
            print("loading..")
            print("loading...")
            print(f"variz ba movafaghiat anjam shod: {amount}")
            print(f"bardasht ba movafaghiat anjam shod: {amount}")
        else:
            print("mojodi kafi nmibashad!!!")

    def cart_be_cart(self, other_account, amount):
        if self.mojodi >= amount:
            self.mojodi -= amount
            other_account.mojodi += amount
            self.show_mojodi()
            other_account.show_mojodi()
            print("loading.")
            print("loading..")
            print("loading...")
            print(f"cart be cart ba movafaghiat anjam shod: {amount}")
        else:
            print("mojodi kafi nmibashad!!!")

def save_accounts(accounts):
    with open ("accounts.txt", "w", encoding="utf-8")as file:
        for account in accounts:
            file.write(f"{account.name}|{account.idcart}|{account.mojodi}\n")

def load_account():
    accounts = []
    if os.path.exists("accounts.txt"):
        with open ("accounts.txt", "r", encoding="utf-8")as file:
            for line in file:
                name, idcart, mojodi = line.strip().split("|")
                account = AccountBank(name, int(idcart), int(mojodi))
                accounts.append(account)
    return accounts

def delete_account(accounts, accounts_id):
        if 1 <= accounts_id  <= len(accounts):
            accounts.pop(accounts_id - 1)
            save_accounts(accounts)
            print("account delete successfully!")
        else:
            print("account not found!!!")

