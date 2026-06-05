atm_vault_balance = 50000000 
user_account_balance = 10000000

def  display_balances():
    global atm_vault_balance
    global user_account_balance
    print("--- SỐ DƯ TÀI KHOẢN ---")
    print(f"Tài khoản của bạn: {user_account_balance:,} VND")
    print(f"(Debug) Tiền mặt trong ATM: {atm_vault_balance:,} VND")

def deposit_money(amount):
    global atm_vault_balance
    global user_account_balance
    if amount <= 0:
        print("Số tiền nạp phải lớn hơn 0.")
        return False
    user_account_balance += amount
    atm_vault_balance += amount
    print(f"Giao dịch thành công! Số dư tài khoản hiện tại: {user_account_balance:,} VND.")
    return True

def check_withdrawal_rules(amount):
    global atm_vault_balance
    global user_account_balance
    fee = 1100
    total_deduction = amount + fee

    if total_deduction > user_account_balance:
        return "Không có tiền trong tài khoản", total_deduction, fee
    if amount > atm_vault_balance:
        return "ATM không đủ tiền", total_deduction, fee
    return "OK", total_deduction, fee

def execute_withdrawal(total_deduction, amount_to_dispense, fee):
    global atm_vault_balance
    global user_account_balance
    user_account_balance -= total_deduction
    atm_vault_balance -= amount_to_dispense
    print("Giao dịch đang xử lý...")
    print(f"Phí giao dịch: {fee:,} VND")
    print(f"Bạn đã rút thành công {amount_to_dispense:,} VND.")
    print(f"Số dư tài khoản còn lại: {user_account_balance:,} VND.")


def deposit():
    global atm_vault_balance
    global user_account_balance
    print("--- NẠP TIỀN ---")
    try:
        amount = int(input("Nhập số tiền muốn nạp: "))
        deposit_money(amount) 
    except ValueError:
        print("Dữ liệu nhập vào phải là số nguyên.")

def withdraw():
    global atm_vault_balance
    global user_account_balance
    print("--- RÚT TIỀN ---")
    try:
        amount = int(input("Nhập số tiền cần rút: "))
        status, total_deduction, fee = check_withdrawal_rules(amount)
        if status == "Không có tiền trong tài khoản":
            print("Giao dịch thất bại: Số dư tài khoản không đủ.")
        elif status == "ATM không đủ tiền":
            print("Giao dịch thất bại: Máy ATM không đủ tiền mặt để phục vụ.")
        elif status == "OK":
            execute_withdrawal(total_deduction, amount, fee)
    except ValueError:
        print("Dữ liệu nhập vào phải là số nguyên.")

while True:
    choice = int(input("""
============= SMART ATM =============
1. Xem số dư
2. Nạp tiền
3. Rút tiền
4. Kết thúc giao dịch
=====================================
Vui lòng chọn giao dịch (1-4):
"""))
    match choice:
        case 1:
            display_balances()
        case 2:
            deposit()
        case 3:
            withdraw()
        case 4:
            print("Cảm ơn quý khách đã sử dụng dịch vụ!")
            break
        case _:
            print("Lựa chọn không hợp lệ")
