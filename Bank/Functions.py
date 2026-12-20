##This is a function.py file.

from Storage import all_accounts
from ErrorHandling import AccountNotFoundError, DepositAmountError
from Bank import Bank


def findAccountByAccountNumber(acc_number):
    for account in all_accounts:
        if acc_number == account._account_number:
            return account
    else:
        raise AccountNotFoundError('No account found with given account number.')

def createAccount():
    name = input('Enter account holder name: ')
    address = input('Enter your address: ')
    job = input('Enter your job title: ')
    print('NOTE: Initial deposit amount must be more than Rs.100.')
    initial_balance = int(input('Enter your initial balance to deposit: '))

    if initial_balance > 100:
        b = Bank(name, address, job, initial_balance)
        all_accounts.append(b)
        print(f'Account created with name {name} and A/C no. {b._account_number}.')
        print(f'Rs.{initial_balance} has been deposited to A/C no. {b._account_number}.\n')
    else:
        raise DepositAmountError('Deposit amount must be more than Rs.100.')