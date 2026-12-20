import os
import hashlib
import time 
from datetime import datetime

ACCOUNTS_FILE = "accounts.txt"
HISTORY_FILE = "history.txt"
DEFAULT_PIN = "0000"  # ramz hesab haye ghadimi (bedoon ramz)


# ---------- ابزارها ----------
def hash_pin(pin):
    return hashlib.sha256(pin.encode()).hexdigest()


def get_int(prompt, allow_back=True):
    """Adad migire. Agar allow_back=True bashe va karbar 0 bezane -> None (bargasht)."""
    while True:
        text = input(prompt).strip()
        if allow_back and text == "0":
            return None
        if text.isdigit():
            return int(text)
        print("lotfan faghat adad vared konid!")


def get_amount(prompt):
    """Mablagh (bozorgtar az 0) migire. 0 = bargasht -> None"""
    return get_int(prompt)


def find_account(accounts, text):
    """Ba shomare cart ya esm account peyda mikone."""
    text = text.strip()
    for acc in accounts:
        if str(acc.idcart) == text or acc.name.lower() == text.lower():
            return acc
    return None


def card_exists(accounts, idcart):
    return any(acc.idcart == idcart for acc in accounts)


def ask_pin(account):
    for attempt in range(3):
        if hash_pin(input("ramz cart ra vared konid: ")) == account.pin_hash:
            return True
        print(f"ramz eshtebah ast! ({2 - attempt} talash baghi mande)")
    print("tedad talash ha tamam shod!")
    return False


# ---------- تاریخچه ----------
def add_history(idcart, kind, amount, balance):
    now = datetime.now().strftime("%Y-%m-%d %H:%M")
    with open(HISTORY_FILE, "a", encoding="utf-8") as f:
        f.write(f"{idcart}|{now}|{kind}|{amount}|{balance}\n")


def show_history(idcart):
    found = False
    print("\n<<<tarikhche tarakonesh ha>>>")
    print("==============================")
    if os.path.exists(HISTORY_FILE):
        with open(HISTORY_FILE, "r", encoding="utf-8") as f:
            for line in f:
                parts = line.strip().split("|")
                if len(parts) == 5 and parts[0] == str(idcart):
                    print(f"{parts[1]} | {parts[2]:<8} | mablagh: {parts[3]} | mojodi: {parts[4]}")
                    found = True
    if not found:
        print("hanuz tarakoneshi sabt nashode!")
    print("==============================\n")


# ---------- کلاس ----------
class AccountBank:
    def __init__(self, name, idcart, mojodi, pin_hash):
        self.name = name
        self.idcart = idcart
        self.mojodi = mojodi
        self.pin_hash = pin_hash

    def show_mojodi(self):
        print(f"\naccount name: {self.name}")
        print(f"your idcart: {self.idcart}")
        print(f"mojodi: {self.mojodi}\n")

    @staticmethod
    def _loading():
        print("loading.")
        time.sleep(1)
        print("loading..")
        time.sleep(1)
        print("loading...")
        time.sleep(1)


    def variz(self, amount):
        if amount <= 0:
            print("mablagh bayad bozorgtar az 0 bashad!")
            return False
        self.mojodi += amount
        add_history(self.idcart, "variz", amount, self.mojodi)
        self.show_mojodi()
        self._loading()
        print(f"variz ba movafaghiat anjam shod: {amount}")
        return True

    def bardasht(self, amount):
        if amount <= 0:
            print("mablagh bayad bozorgtar az 0 bashad!")
            return False
        if self.mojodi < amount:
            print("mojodi kafi nmibashad!!!")
            return False
        self.mojodi -= amount
        add_history(self.idcart, "bardasht", amount, self.mojodi)
        self.show_mojodi()
        self._loading()
        print(f"bardasht ba movafaghiat anjam shod: {amount}")
        return True

    def cart_be_cart(self, other_account, amount):
        if other_account is self:
            print("nemitavanid be hesab khodetan cart be cart konid!")
            return False
        if amount <= 0:
            print("mablagh bayad bozorgtar az 0 bashad!")
            return False
        if self.mojodi < amount:
            print("mojodi kafi nmibashad!!!")
            return False
        self.mojodi -= amount
        other_account.mojodi += amount
        add_history(self.idcart, "ersal", amount, self.mojodi)
        add_history(other_account.idcart, "daryaft", amount, other_account.mojodi)
        self.show_mojodi()
        other_account.show_mojodi()
        self._loading()
        print(f"cart be cart ba movafaghiat anjam shod: {amount}")
        return True


# ---------- ذخیره و بارگذاری ----------
def save_accounts(accounts):
    with open(ACCOUNTS_FILE, "w", encoding="utf-8") as file:
        for a in accounts:
            file.write(f"{a.name}|{a.idcart}|{a.mojodi}|{a.pin_hash}\n")


def load_account():
    accounts = []
    if not os.path.exists(ACCOUNTS_FILE):
        return accounts
    with open(ACCOUNTS_FILE, "r", encoding="utf-8") as file:
        for number, line in enumerate(file, start=1):
            line = line.strip()
            if not line:
                continue
            parts = line.split("|")
            if len(parts) == 3:  # hesab ghadimi bedoon ramz
                parts.append(hash_pin(DEFAULT_PIN))
            if len(parts) != 4:
                print(f"khat {number} dar {ACCOUNTS_FILE} kharab ast va rad shod.")
                continue
            name, idcart, mojodi, pin_hash = parts
            try:
                accounts.append(AccountBank(name, int(idcart), int(mojodi), pin_hash))
            except ValueError:
                print(f"khat {number} dar {ACCOUNTS_FILE} kharab ast va rad shod.")
    return accounts


def delete_account(accounts, accounts_id):
    if 1 <= accounts_id <= len(accounts):
        accounts.pop(accounts_id - 1)
        save_accounts(accounts)
        print("account delete successfully!")
    else:
        print("account not found!!!")
