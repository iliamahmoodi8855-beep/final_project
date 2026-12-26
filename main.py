
class BankAccount:

    # فاز اول و چهارم: سازنده
    def __init__(self, owner, balance, is_active=True):
        self.owner = owner
        self.is_active = is_active
        self._balance = 0
        self.balance = balance
        self._history = []

    # فاز اول: دریافت موجودی
    @property
    def balance(self):
        return self._balance

    # فاز اول و چهارم: تغییر موجودی همراه با اعتبارسنجی
    @balance.setter
    def balance(self, value):

        if not self.is_active:
            raise ValueError("Account is closed")

        if value < 0:
            raise ValueError("Balance cannot be negative")

        self._balance = value

    # فاز اول و دوم: واریز وجه
    def deposit(self, amount):

        if amount <= 0:
            raise ValueError("Deposit amount must be positive")

        self.balance += amount
        self._history.append(f"Deposit: {amount}")

    # فاز اول و دوم: برداشت وجه
    def withdraw(self, amount):

        if amount <= 0:
            raise ValueError("Withdrawal amount must be positive")

        if amount > self.balance:
            raise ValueError("Insufficient balance")

        self.balance -= amount
        self._history.append(f"Withdraw: {amount}")

    # فاز دوم: تاریخچه تراکنش ها
    @property
    def history(self):
        return self._history.copy()

    # فاز دوم: تعداد تراکنش ها
    def __len__(self):
        return len(self._history)

    # فاز دوم: دسترسی به تراکنش ها با ایندکس
    def __getitem__(self, index):
        return self._history[index]

    # فاز سوم: نمایش اطلاعات حساب
    def __str__(self):
        return f"Account {self.owner} | Balance: {self.balance} Toman"

    # فاز سوم: نمایش نحوه ساخت شیء
    def __repr__(self):
        return f"BankAccount({self.owner!r}, {self.balance!r})"

    # فاز سوم: مقایسه برابری
    def __eq__(self, other):
        if not isinstance(other, BankAccount):
            return NotImplemented

        return self.balance == other.balance

    # فاز سوم: مقایسه کوچک تر بودن
    def __lt__(self, other):
        if not isinstance(other, BankAccount):
            return NotImplemented

        return self.balance < other.balance

    # فاز سوم: مقایسه بزرگ تر بودن
    def __gt__(self, other):
        if not isinstance(other, BankAccount):
            return NotImplemented

        return self.balance > other.balance

    # فاز سوم: جمع دو حساب
    def __add__(self, other):
        if not isinstance(other, BankAccount):
            return NotImplemented

        new_owner = f"{self.owner} & {other.owner}"
        new_balance = self.balance + other.balance

        return BankAccount(new_owner, new_balance)

    # فاز سوم: افزایش موجودی با +=
    def __iadd__(self, amount):
        self.deposit(amount)
        return self

    # فاز چهارم: غیرفعال کردن حساب
    def close_account(self):
        self.is_active = False

    # فاز چهارم: تبدیل موجودی به float
    def __float__(self):
        return float(self.balance)

    # فاز چهارم: بررسی وضعیت منطقی حساب
    def __bool__(self):
        return self.is_active and self.balance > 0


# تابع اصلی برای آزمایش پروژه
def main():

    print("----- 1. Create Account -----")

    account = BankAccount("Ali", 5000)
    print(account)

    print("----- 2. Transactions and History -----")

    account.deposit(2000)
    account.withdraw(1000)

    print("History:", account.history)
    print("Number of transactions:", len(account))

    print("----- 3. Balance Validation -----")

    try:
        account.balance = -500
    except ValueError as e:
        print("Error:", e)

    print("Current balance:", account.balance)

    print("----- 4. Create Second Account -----")

    acc2 = BankAccount("Reza", 3000)
    print(acc2)

    print("----- 5. Comparison Operators -----")

    print("Equality:", account == acc2)
    print("Greater:", account > acc2)

    print("----- 6. Addition Operator -----")

    acc3 = account + acc2
    print(acc3)

    print("----- 7. Close Account -----")

    account.close_account()

    try:
        account.deposit(1000)
    except ValueError as e:
        print("Error:", e)

    print("----- 8. Type Conversion and Boolean Evaluation -----")

    print("Float balance:", float(account))

    if account:
        print("Account is active and has balance.")
    else:
        print("Account is inactive or has no balance.")


if __name__ == "__main__":
    main()
