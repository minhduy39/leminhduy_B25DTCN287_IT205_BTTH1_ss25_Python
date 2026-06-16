# PHẦN 1: PHÂN TÍCH VÀ THIẾT KẾ GIẢI PHÁP
# 1. THIẾT KẾ CLASS BankAccount
# Class Attributes:
# - bank_name = "Vietcombank" .Là thuộc tính dùng chung cho toàn bộ hệ thống.
# - transaction_fee = 2000. Là phí giao dịch mặc định áp dụng cho tất cả tài khoản.
# Instance Attributes:
# - account_number Lưu số tài khoản của từng khách hàng.
# - _account_name Lưu tên chủ tài khoản.
# - __balance
#   Là thuộc tính private (Name Mangling).
#   Chỉ được phép thay đổi thông qua các phương thức deposit() và withdraw().
# Thuộc tính sử dụng @property:
# a. balance
# - Sử dụng @property để chỉ cho phép đọc số dư.
# - Không có setter nhằm đảm bảo tính đóng gói dữ liệu.
# - Người dùng không thể gán trực tiếp:
#   account.balance = 1000000
# b. account_name
# - Sử dụng @property để lấy tên tài khoản.
# - Sử dụng @account_name.setter để cập nhật tên.
# - Khi cập nhật:
#     + Loại bỏ khoảng trắng thừa.
#     + Chuyển thành chữ IN HOA.
#     + Không cho phép tên rỗng.

# 2. PHÂN BIỆT CÁC LOẠI METHOD
# a. validate_account_number(). Sử dụng @staticmethod vì:
# - Phương thức chỉ thực hiện kiểm tra dữ liệu đầu vào.
# - Không sử dụng thuộc tính của đối tượng (self).
# - Không sử dụng thuộc tính của lớp (cls).
# Ví dụ:
# BankAccount.validate_account_number("1234567890")
# b. update_transaction_fee()
# Sử dụng @classmethod vì:
# - Phương thức cần thay đổi Class Attribute
#   transaction_fee.
# - Khi phí giao dịch thay đổi thì toàn bộ tài khoản trong hệ thống đều áp dụng mức phí mới.
# - Cần truy cập lớp thông qua tham số cls.
# Ví dụ:
# BankAccount.update_transaction_fee(5000)
# Sau khi cập nhật:
# BankAccount.transaction_fee == 5000
# Tất cả đối tượng BankAccount đều sử dụng phí mới.

class BankAccount:
    bank_name = "Vietcombank"
    transaction_fee = 2000

    def __init__(self, account_number, account_name):
        self.account_number = account_number
        self._account_name = ""
        self.__balance = 0
        self.account_name = account_name

    @property
    def balance(self):
        return self.__balance

    @property
    def account_name(self):
        return self._account_name

    @account_name.setter
    def account_name(self, new_name):
        cleaned_name = " ".join(new_name.strip().split())
        if cleaned_name == "":
            print("Tên tài khoản không được để trống")
            return
        self._account_name = cleaned_name.upper()

    @staticmethod
    def validate_account_number(account_number):
        return (
            isinstance(account_number, str)
            and account_number.isdigit()
            and len(account_number) == 10
        )

    @classmethod
    def update_transaction_fee(cls, new_fee):
        cls.transaction_fee = new_fee

    def deposit(self, amount):
        if amount <= 0:
            print("Số tiền giao dịch phải lớn hơn 0")
            return False
        self.__balance += amount
        return True

    def withdraw(self, amount):
        if amount <= 0:
            print("Số tiền giao dịch phải lớn hơn 0")
            return False
        total_amount = amount + BankAccount.transaction_fee
        if self.__balance < total_amount:
            print("Giao dịch thất bại. Số dư không đủ để thanh toán số tiền và phí giao dịch")
            return False
        self.__balance -= total_amount
        return True

    def display_info(self):
        print("\n--- THÔNG TIN TÀI KHOẢN ---")
        print(f"Ngân hàng: {BankAccount.bank_name}")
        print(f"Số tài khoản: {self.account_number}")
        print(f"Tên chủ tài khoản: {self.account_name}")
        print(f"Số dư hiện tại: {self.balance:,} VND")
        print(f"Phí giao dịch: {BankAccount.transaction_fee:,} VND")

current_account = None
while True:
    print("\n===== VIETCOMBANK DIGIBANK SIMULATOR =====")
    print("1. Mở tài khoản mới")
    print("2. Xem thông tin tài khoản")
    print("3. Giao dịch Nạp / Rút tiền")
    print("4. Cập nhật Tên chủ tài khoản")
    print("5. Đổi phí giao dịch hệ thống")
    print("6. Thoát chương trình")
    print("==========================================")
    choice = input("Chọn chức năng (1-6): ")
    match choice:
        case "1":
            print("\n--- MỞ TÀI KHOẢN MỚI ---")
            while True:
                account_number = input("Nhập số tài khoản 10 chữ số: ").strip()
                if BankAccount.validate_account_number(account_number):
                    break
                print("Số tài khoản không hợp lệ!")
                print("Số tài khoản phải gồm đúng 10 chữ số.")
            account_name = input(
                "Nhập tên chủ tài khoản: "
            )
            current_account = BankAccount(
                account_number,
                account_name
            )
            print("Mở tài khoản thành công!")
            print(f"Số tài khoản: {current_account.account_number}")
            print(f"Tên chủ tài khoản: {current_account.account_name}")
        case "2":
            if current_account is None:
                print("Hệ thống chưa có thông tin tài khoản")
                print("Vui lòng mở tài khoản ở Chức năng 1 trước.")
            else:
                current_account.display_info()
        case "3":
            if current_account is None:
                print("Hệ thống chưa có thông tin tài khoản")
                print("Vui lòng mở tài khoản ở Chức năng 1 trước.")
                continue
            print("\n--- GIAO DỊCH NẠP / RÚT TIỀN ---")
            print("1. Nạp tiền")
            print("2. Rút tiền")

            transaction_type = input("Chọn loại giao dịch (1-2): ").strip()
            try:
                amount = int(input("Nhập số tiền giao dịch: "))
                match transaction_type:
                    case "1":
                        if current_account.deposit(amount):
                            print(f"Nạp tiền thành công: +{amount:,} VND")
                            print(f"Số dư mới: {current_account.balance:,} VND")
                    case "2":
                        if current_account.withdraw(amount):
                            print(f"Rút tiền thành công: -{amount:,} VND")
                            print(f"Phí giao dịch: {BankAccount.transaction_fee:,} VND")
                            print(f"Số dư mới: {current_account.balance:,} VND")
                        else:
                            print(f"Số dư mới: {current_account.balance:,} VND")
                    case _:
                        print("Lựa chọn giao dịch không hợp lệ.")
            except ValueError:
                print("Vui lòng nhập số hợp lệ.")
        case "4":
            if current_account is None:
                print("Hệ thống chưa có thông tin tài khoản")
                print("Vui lòng mở tài khoản ở Chức năng 1 trước.")
                continue
            print("\n--- CẬP NHẬT TÊN CHỦ TÀI KHOẢN ---")
            old_name = current_account.account_name
            new_name = input("Nhập tên mới: ")
            current_account.account_name = new_name
            if old_name != current_account.account_name:
                print(
                    f"Cập nhật thành công. Tên mới: {current_account.account_name}"
                )
        case "5":
            print("\n--- ĐỔI PHÍ GIAO DỊCH HỆ THỐNG ---")
            print(f"Phí giao dịch hiện tại: {BankAccount.transaction_fee:,} VND")
            try:
                new_fee = int(input("Nhập phí giao dịch mới: "))
                if new_fee < 0:
                    print("Phí giao dịch không được âm")
                    print(f"Phí giao dịch hiện tại vẫn là {BankAccount.transaction_fee:,} VND")
                else:
                    BankAccount.update_transaction_fee(new_fee)
                    print(f"Đã cập nhật phí giao dịch toàn hệ thống thành "f"{BankAccount.transaction_fee:,} VND")
            except ValueError:
                print("Phí giao dịch phải là số nguyên.")
        case "6":
            print("Cảm ơn bạn đã sử dụng Vietcombank Digibank!")
            break
        case _:
            print("Lựa chọn không hợp lệ. Vui lòng chọn từ 1 đến 6.")