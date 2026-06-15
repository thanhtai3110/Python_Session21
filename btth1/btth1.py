# wallet.py

import logging
import re

logging.basicConfig(
    filename="momo_transactions.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


class InvalidAmountError(Exception):
    """Raised when amount is less than or equal to zero."""


class InsufficientBalanceError(Exception):
    """Raised when balance is insufficient."""


class Wallet:
    """Wallet class."""

    def __init__(self):
        self.balance = 0

    def deposit(self, amount):
        """Deposit money."""

        if amount <= 0:
            raise InvalidAmountError(amount)

        self.balance += amount

        logging.info(
            "Deposit successful: +%s VND. Current Balance: %s",
            amount,
            self.balance
        )

    def transfer(self, phone, amount):
        """Transfer money."""

        if amount <= 0:
            raise InvalidAmountError(amount)

        if amount > self.balance:
            raise InsufficientBalanceError(amount)

        if amount >= 10_000_000:
            logging.warning(
                "High value transaction detected: %s VND to %s",
                amount,
                phone
            )

        self.balance -= amount

        logging.info(
            "Transfer successful: -%s VND to %s. "
            "Current Balance: %s",
            amount,
            phone,
            self.balance
        )

    def get_balance(self):
        """Return current balance."""

        logging.info(
            "Balance checked. Current Balance: %s",
            self.balance
        )

        return self.balance


def validate_phone(phone):
    """Validate phone number."""

    return bool(
        re.fullmatch(r"\d{10}", phone)
    )


def display_menu():
    """Display menu."""

    print("\n========== VÍ MOMO GIẢ LẬP ==========")
    print("1. Nạp tiền vào ví")
    print("2. Chuyển tiền")
    print("3. Xem số dư hiện tại")
    print("4. Thoát chương trình")
    print("=====================================")


def deposit_menu(wallet):
    """Deposit workflow."""

    print("\n--- NẠP TIỀN VÀO VÍ ---")

    try:
        amount = int(
            input("Nhập số tiền cần nạp: ")
        )

        wallet.deposit(amount)

        print(
            f"\nNạp tiền thành công: +{amount:,} VND"
        )

        print(
            f"Số dư hiện tại: {wallet.balance:,} VND"
        )

    except ValueError:
        logging.error(
            "ValueError: Invalid numeric input for deposit."
        )

        print(
            "Lỗi: Vui lòng nhập số tiền hợp lệ."
        )

    except InvalidAmountError as error:
        logging.error(
            "InvalidAmountError: Attempted to process %s VND.",
            error
        )

        print(
            "Lỗi: Số tiền giao dịch phải lớn hơn 0."
        )


def transfer_menu(wallet):
    """Transfer workflow."""

    print("\n--- CHUYỂN TIỀN ---")

    phone = input(
        "Nhập số điện thoại người nhận: "
    )

    if not validate_phone(phone):
        print("Số điện thoại không hợp lệ.")
        return

    try:
        amount = int(
            input("Nhập số tiền cần chuyển: ")
        )

        wallet.transfer(
            phone,
            amount
        )

        print(
            f"\nChuyển tiền thành công tới số điện thoại {phone}."
        )

        print(
            f"Số tiền đã chuyển: {amount:,} VND"
        )

        print(
            f"Số dư còn lại: {wallet.balance:,} VND"
        )

    except ValueError:
        logging.error(
            "ValueError: Invalid numeric input for transfer."
        )

        print(
            "Lỗi: Vui lòng nhập số tiền hợp lệ."
        )

    except InvalidAmountError as error:
        logging.error(
            "InvalidAmountError: Attempted to process %s VND.",
            error
        )

        print(
            "Lỗi: Số tiền giao dịch phải lớn hơn 0."
        )

    except InsufficientBalanceError as error:
        logging.error(
            "InsufficientBalanceError: Attempted to transfer "
            "%s VND with balance %s VND.",
            error,
            wallet.balance
        )

        print(
            "Giao dịch thất bại: Số dư của bạn không đủ."
        )


def balance_menu(wallet):
    """Display balance."""

    print("\n--- SỐ DƯ VÍ MOMO ---")

    print(
        f"Số dư hiện tại: "
        f"{wallet.get_balance():,} VND"
    )


def main():
    """Main program."""

    wallet = Wallet()

    while True:
        display_menu()

        choice = input(
            "Chọn chức năng (1-4): "
        )

        match choice:
            case "1":
                deposit_menu(wallet)

            case "2":
                transfer_menu(wallet)

            case "3":
                balance_menu(wallet)

            case "4":
                logging.info(
                    "System shutdown"
                )

                print(
                    "Cảm ơn bạn đã sử dụng dịch vụ."
                )

                break

            case _:
                print(
                    "Lựa chọn không hợp lệ."
                )


if __name__ == "__main__":
    main()