import random
from ErrorHandling import DepositAmountError, WithdrawAmountError

class Bank:
    def __init__(self, name, address, job_title, initial_balance):
        self.__name = name
        self.__address = address
        self.__job_title = job_title
        self.__initial_balance = initial_balance
        self._account_number = "".join(str(random.randint(0, 9)) for i in range(16))

    # Deposit Amount
    def depositAmount(self, amount):
        if amount > 100:
            self.__initial_balance += amount
            print(f'Rs.{amount} has been deposited to A/C no. {self._account_number}.')
            print(f'Available Balance: Rs.{self.__initial_balance}\n')
        else:
            raise DepositAmountError('Deposit amount must be more than Rs.100.')

    def withdrawAmount(self, amount):
        if amount < self.__initial_balance:
            self.__initial_balance -= amount
            print(f'Rs.{amount} has been withdrawn from A/C no. {self._account_number}.')
            print(f'Available Balance: Rs.{self.__initial_balance}\n')
        else:
            raise WithdrawAmountError('Withdraw amount must be less than available balance.')

    def userDetails(self):
        print(f'Account Holder Name: {self.__name}')
        print(f'Account Number: {self._account_number}')
        print(f'Account Balance: Rs.{self.__initial_balance}')
        print(f'User Address: {self.__address}')
        print(f'Job Title: {self.__job_title}\n')