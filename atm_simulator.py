# ATM Simulator - Python 3 console application
# Uses only: if/elif/else, for, while, lists and basic built-ins.

# ---------------- Account configuration ----------------
pin = "1234"
balance = 1000
opening_balance = 1000
MAX_ATTEMPTS = 3
DEPOSIT_LIMIT = 10000
WITHDRAW_SESSION_LIMIT = 2000
total_withdrawn = 0

history = []                 # records: [type, amount, balance_after]
denominations = [200, 100, 50]

# ---------------- Login ----------------
print("=" * 36)
print("   WELCOME TO THE ATM SIMULATOR")
print("=" * 36)

attempts = 0
logged_in = False
while attempts < MAX_ATTEMPTS and not logged_in:
    entered = input("Enter PIN: ")
    pin_ok = len(entered) == 4
    for ch in entered:
        if ch < "0" or ch > "9":
            pin_ok = False
    if pin_ok and entered == pin:
        logged_in = True
        print("Login successful.")
    else:
        attempts = attempts + 1
        left = MAX_ATTEMPTS - attempts
        if left > 0:
            print("Incorrect PIN. Attempts remaining:", left)

if not logged_in:
    print("Access denied. Too many failed attempts.")

# ---------------- Main menu loop ----------------
running = logged_in
while running:
    print("")
    print("========== ATM MAIN MENU ==========")
    print("1. Check balance      5. Transaction history")
    print("2. Deposit cash       6. Filter transactions")
    print("3. Withdraw cash      7. Session summary")
    print("4. Change PIN         8. Exit")
    choice = input("Select an option (1-8): ")

    show_summary = False

    if choice == "1":
        print("Current balance: EGP", balance)

    elif choice == "2":
        text = input("Enter deposit amount (EGP 1 - 10000): ")
        valid = len(text) >= 1 and len(text) <= 5
        for ch in text:
            if ch < "0" or ch > "9":
                valid = False
        if not valid:
            print("Error: invalid amount. Digits only, 1 to 5 digits.")
        else:
            amount = int(text)
            if amount < 1 or amount > DEPOSIT_LIMIT:
                print("Error: amount must be between EGP 1 and EGP", DEPOSIT_LIMIT)
            else:
                print("Proposed deposit: EGP", amount)
                answer = input("Confirm (Y/N): ")
                while not (answer == "Y" or answer == "y" or answer == "N" or answer == "n"):
                    print("Please enter Y or N.")
                    answer = input("Confirm (Y/N): ")
                if answer == "Y" or answer == "y":
                    balance = balance + amount
                    history.append(["Deposit", amount, balance])
                    print("Deposit successful.")
                    print("Deposited: EGP", amount)
                    print("Balance: EGP", balance)
                else:
                    print("Deposit cancelled.")

    elif choice == "3":
        remaining_allowance = WITHDRAW_SESSION_LIMIT - total_withdrawn
        text = input("Enter withdrawal amount (multiple of 50): ")
        valid = len(text) >= 1 and len(text) <= 5
        for ch in text:
            if ch < "0" or ch > "9":
                valid = False
        if not valid:
            print("Error: invalid amount. Digits only, 1 to 5 digits.")
        else:
            amount = int(text)
            if amount <= 0 or amount % 50 != 0:
                print("Error: amount must be a positive multiple of EGP 50.")
            elif amount > balance:
                print("Error: insufficient balance.")
            elif amount > remaining_allowance:
                print("Error: session withdrawal limit exceeded. Only EGP",
                      remaining_allowance, "remains.")
            else:
                print("Proposed withdrawal: EGP", amount)
                answer = input("Confirm (Y/N): ")
                while not (answer == "Y" or answer == "y" or answer == "N" or answer == "n"):
                    print("Please enter Y or N.")
                    answer = input("Confirm (Y/N): ")
                if answer == "Y" or answer == "y":
                    balance = balance - amount
                    total_withdrawn = total_withdrawn + amount
                    history.append(["Withdrawal", amount, balance])

                    # fewest notes using the denominations list
                    left_to_pay = amount
                    counts = []
                    for d in denominations:
                        notes = left_to_pay // d
                        left_to_pay = left_to_pay - notes * d
                        counts.append(notes)

                    print("Withdrawal successful.")
                    print("Withdrawn: EGP", amount)
                    line = "Cash: "
                    first = True
                    for i in range(len(denominations)):
                        if counts[i] > 0:
                            if not first:
                                line = line + ", "
                            line = line + str(denominations[i]) + " x " + str(counts[i])
                            first = False
                    print(line)
                    print("Balance: EGP", balance)
                    print("Remaining withdrawal allowance: EGP",
                          WITHDRAW_SESSION_LIMIT - total_withdrawn)
                else:
                    print("Withdrawal cancelled.")

    elif choice == "4":
        current = input("Enter current PIN: ")
        if current != pin:
            print("Error: incorrect current PIN.")
        else:
            new1 = input("Enter new PIN: ")
            new2 = input("Re-enter new PIN: ")
            ok = True
            if new1 != new2:
                ok = False
                print("Error: PIN entries do not match.")
            if ok and len(new1) != 4:
                ok = False
                print("Error: PIN must contain exactly 4 digits.")
            if ok:
                for ch in new1:
                    if ch < "0" or ch > "9":
                        ok = False
                if not ok:
                    print("Error: PIN must contain digits only.")
            if ok and new1 == pin:
                ok = False
                print("Error: new PIN must differ from the current PIN.")
            if ok:
                pin = new1
                print("PIN changed successfully.")

    elif choice == "5":
        print("")
        print("------- TRANSACTION HISTORY -------")
        if len(history) == 0:
            print("No transactions yet.")
        else:
            number = 0
            for rec in history:
                number = number + 1
                print(number, "|", rec[0], "|", rec[1], "| Balance:", rec[2])

    elif choice == "6":
        print("Filter: 1. Deposits only   2. Withdrawals only")
        f = input("Select filter (1-2): ")
        if f != "1" and f != "2":
            print("Error: invalid filter choice.")
        else:
            wanted = "Deposit"
            if f == "2":
                wanted = "Withdrawal"
            print("")
            print("------- FILTERED:", wanted, "-------")
            number = 0
            found = 0
            found_total = 0
            for rec in history:
                number = number + 1
                if rec[0] == wanted:
                    found = found + 1
                    found_total = found_total + rec[1]
                    print(number, "|", rec[0], "|", rec[1], "| Balance:", rec[2])
            if found == 0:
                print("No matching transactions.")
            else:
                print("Count:", found, "| Total: EGP", found_total)

    elif choice == "7":
        show_summary = True

    elif choice == "8":
        show_summary = True
        running = False

    else:
        print("Error: invalid menu choice. Enter a number from 1 to 8.")

    # ---------------- Session summary (read-only) ----------------
    if show_summary:
        dep_count = 0
        dep_total = 0
        dep_largest = 0
        wd_count = 0
        wd_total = 0
        wd_largest = 0
        for rec in history:
            if rec[0] == "Deposit":
                dep_count = dep_count + 1
                dep_total = dep_total + rec[1]
                if rec[1] > dep_largest:
                    dep_largest = rec[1]
            else:
                wd_count = wd_count + 1
                wd_total = wd_total + rec[1]
                if rec[1] > wd_largest:
                    wd_largest = rec[1]
        print("")
        print("========== SESSION SUMMARY ==========")
        print("Opening balance: EGP", opening_balance)
        print("Deposits:", dep_count, "/ EGP", dep_total)
        print("Withdrawals:", wd_count, "/ EGP", wd_total)
        print("Current balance: EGP", balance)
        print("Remaining withdrawal allowance: EGP",
              WITHDRAW_SESSION_LIMIT - wd_total)
        if dep_count > 0:
            print("Largest deposit: EGP", dep_largest)
        else:
            print("Largest deposit: none")
        if wd_count > 0:
            print("Largest withdrawal: EGP", wd_largest)
        else:
            print("Largest withdrawal: none")

if logged_in:
    print("")
    print("Thank you for using the ATM Simulator. Goodbye!")
