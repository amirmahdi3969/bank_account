from iranicart import *

accounts = load_account()

choice = 0
if __name__ == "__main__":
    while True:
        print("<<<welcome to iranicart bank>>>")
        print("===================================")
        print("1. your cart information")
        print("2. variz be hesab")
        print("3. bardasht az hesab")
        print("4. cart be cart")
        print("5. creat new account")
        print("6. delete account")
        print("7. khoroj az hesab")
        print("===================================")
        choice = int(input("please choice your option: "))

        if choice == 1:
            print("<<<your accounts>>>") 
            for i , account in enumerate(accounts):
                print(f"{i+1}. {account.name}")

            print("================================")
            choice = int(input("witch account do you want to see?: "))

            if 1 <= choice <= len(accounts):
                accounts[choice - 1].show_mojodi()
                save_accounts(accounts)
            else:
                print("choice a wrong number!!!")
                    

        elif choice == 2:
            print("<<<variz be hesab>>>")
            print("====================")
            idcart = (input("enter your idcart or name account: "))
            amount = int(input("lotfan mablagh variz ro vared knid: "))
            for account in accounts:
                if str(account.idcart) == idcart or account.name.lower() == idcart.lower():
                    account.variz(amount)
                    save_accounts(accounts)
            

        elif choice == 3:
            print("<<<bardasht az hesab>>>")
            print("========================")
            amount = int(input("lotfan mablagh bardasht ro vared knid: "))
            idcart = (input("enter your idcart or name account: "))
            for account in accounts:
                if str(account.idcart) == idcart or account.name.lower() == idcart.lower():
                    account.bardasht(amount)
                    save_accounts(accounts)
                     

        elif choice == 4:
            print("<<<cart be cart>>>")
            print("===================")
            idcart1 = (input("lotfan shomare cart khod ra vared knid: "))
            idcart2 = (input("lotfan shomare cart maghsad ro vared knid: "))
            amount = int(input("lotfan mablagh variz ro vared knid: "))
            for account in accounts:
                if str(account.idcart) == idcart1 or account.name.lower() == idcart1:
                    for account2 in accounts:
                        if str(account2.idcart) == idcart2 or account2.name.lower() == idcart2:
                            account.cart_be_cart(account2, amount)
                            save_accounts(accounts)
                            print("...")
                            print("cart be cart ba movafaghiat anjam shod.")
        elif choice == 5:
            new_account = input("esm account ra vared knid: ")
            new_idcart = int(input("shomare cart ra vared knid: "))
            new_acct = AccountBank(new_account, new_idcart, 0) 
            accounts.append(new_acct)
            save_accounts(accounts)
            print("account created successfully.")

        elif choice == 6:
            print("<<<delete account>>>")
            print("=====================")
            for i , account in enumerate(accounts):
                print(f"{i+1}. {account.name}")
            
            account_id = int(input("enter account id(0 to back menu): "))
    
            if account_id == 0:
                print("back>>>")
                continue
            
            delete_account(accounts, account_id)
            


        elif choice == 7:
            print("<<<khoroj az iranicart>>>")
            choice = input("aya mikhaid az barname kharej shavid? (y/n): ")
            if choice.lower() == "y":
                print("<<<khoroj az barname>>>")
                break
            else:
                continue

