from iranicart import *

accounts = load_account()

# gozine hayi ke hesab lazem darand
NEED_ACCOUNT = (1, 2, 3, 4, 6, 8)


def pick_account(prompt):
    """Hesab ra ba cart/esm migire. 0 = bargasht. Agar peyda nashod None."""
    text = input(prompt).strip()
    if text == "0":
        return None
    account = find_account(accounts, text)
    if account is None:
        print("hesab peyda nashod!")
    return account


def list_accounts():
    for i, account in enumerate(accounts):
        print(f"{i + 1}. {account.name}")


if __name__ == "__main__":
    while True:
        print("\n<<<welcome to iranicart bank>>>")
        print("===================================")
        print("1. your cart information")
        print("2. variz be hesab")
        print("3. bardasht az hesab")
        print("4. cart be cart")
        print("5. creat new account")
        print("6. delete account")
        print("8. tarikhche tarakonesh ha")
        print("7. khoroj az hesab")
        print("===================================")
        choice = get_int("please choice your option: ", allow_back=False)

        if choice < 1 or choice > 8:
            print("gozine eshtebah ast!")
            continue

        if choice in NEED_ACCOUNT and not accounts:
            print("khata: aval bayad account khod ra besazid! (gozine 5)")
            continue

        if choice == 1:
            print("<<<your accounts>>>")
            list_accounts()
            print("================================")
            number = get_int("which account do you want to see? (0 = back): ")
            if number is None:
                continue
            if 1 <= number <= len(accounts):
                account = accounts[number - 1]
                if ask_pin(account):
                    account.show_mojodi()
            else:
                print("choice a wrong number!!!")

        elif choice == 2:
            print("<<<variz be hesab>>>")
            print("====================")
            account = pick_account("idcart ya esm account (0 = back): ")
            if account is None:
                continue
            if not ask_pin(account):
                continue
            amount = get_amount("mablagh variz (0 = back): ")
            if amount is None:
                continue
            if account.variz(amount):
                save_accounts(accounts)

        elif choice == 3:
            print("<<<bardasht az hesab>>>")
            print("========================")
            account = pick_account("idcart ya esm account (0 = back): ")
            if account is None:
                continue
            if not ask_pin(account):
                continue
            amount = get_amount("mablagh bardasht (0 = back): ")
            if amount is None:
                continue
            if account.bardasht(amount):
                save_accounts(accounts)

        elif choice == 4:
            print("<<<cart be cart>>>")
            print("===================")
            source = pick_account("cart/esm shoma (0 = back): ")
            if source is None:
                continue
            if not ask_pin(source):
                continue
            target = pick_account("cart/esm maghsad (0 = back): ")
            if target is None:
                continue
            amount = get_amount("mablagh (0 = back): ")
            if amount is None:
                continue
            if source.cart_be_cart(target, amount):
                save_accounts(accounts)
                

        elif choice == 5:
            print("<<<creat new account>>>")
            print("=======================")
            name = input("esm account (0 = back): ").strip()
            if name == "0":
                continue
            if not name or "|" in name:
                print("esm namotabar ast!")
                continue
            if find_account(accounts, name):
                print("in esm ghablan sabt shode!")
                continue

            new_idcart = get_int("shomare cart (0 = back): ")
            if new_idcart is None:
                continue
            if card_exists(accounts, new_idcart):
                print("in shomare cart ghablan sabt shode!")
                continue

            pin = input("yek ramz 4 raghami entekhab konid: ").strip()
            if not (pin.isdigit() and len(pin) == 4):
                print("ramz bayad daghighan 4 raghām bashad!")
                continue

            accounts.append(AccountBank(name, new_idcart, 0, hash_pin(pin)))
            save_accounts(accounts)
            print("account created successfully.")

        elif choice == 6:
            print("<<<delete account>>>")
            print("=====================")
            list_accounts()
            account_id = get_int("enter account id (0 = back): ")
            if account_id is None:
                print("back>>>")
                continue
            if not (1 <= account_id <= len(accounts)):
                print("account not found!!!")
                continue
            if not ask_pin(accounts[account_id - 1]):
                continue
            sure = input("aya motmaen hastid? (y/n): ")
            if sure.lower() == "y":
                delete_account(accounts, account_id)


        elif choice == 8:
            print("<<<tarikhche>>>")
            account = pick_account("idcart ya esm account (0 = back): ")
            if account is None:
                continue
            if ask_pin(account):
                show_history(account.idcart)


        elif choice == 7:
            print("<<<khoroj az iranicart>>>")
            answer = input("aya mikhaid az barname kharej shavid? (y/n): ")
            if answer.lower() == "y":
                print("<<<khoroj az barname>>>")
                break