from ErrorHandling import DepositAmountError, WithdrawAmountError, AccountNotFoundError
from Functions import createAccount, findAccountByAccountNumber

def bankApp():
    while True:
        print('Welcome to Bank App')
        print('1. Create Account')
        print('2. Deposit Amount')
        print('3. Withdraw Amount')
        print('4. User Details')
        print('5. Exit')

        choice = int(input('Enter your transaction choice: '))

        if choice == 1:
            
            y_n = input('Do you want to create an account (yes / no)? ')
            if y_n == 'yes':
                print('Create Account')
                try:
                    createAccount()
                except (DepositAmountError, ValueError) as e:
                    print(f'Error: {e}\n')
            else:
                print('Continue with your transaction.\n')
                
        elif choice == 2:
            
            y_n = input('Do you want to deposit amount (yes / no)? ')
            if y_n == 'yes':
                print('Deposit Amount')
                acc_number = input('Enter your account number: ')
                try:
                    find_acc = findAccountByAccountNumber(acc_number)

                    if find_acc:
                        amount = int(input('Enter your deposit amount: '))
                        find_acc.depositAmount(amount)
                except (DepositAmountError, ValueError, AccountNotFoundError) as e:
                    print(f'Error: {e}\n')
            else:
                print('Continue with your transaction.\n')
            
        elif choice == 3:
            
            y_n = input('Do you want to withdraw amount (yes / no)? ')
            if y_n == 'yes':
                print('Withdraw Amount')
                acc_number = input('Enter your account number: ')
                try:
                    find_acc = findAccountByAccountNumber(acc_number)

                    if find_acc:
                        amount = int(input('Enter your withdraw amount: '))
                        find_acc.withdrawAmount(amount)
                except (WithdrawAmountError, ValueError, AccountNotFoundError) as e:
                    print(f'Error: {e}\n')
            else:
                print('Continue with your transaction.\n')
            
        elif choice == 4:
            y_n = input('Do you want to see user details (yes / no)? ')
            if y_n == 'yes':
                print('User Details')
                acc_number = input('Enter your account number: ')
                try:
                    find_acc = findAccountByAccountNumber(acc_number)

                    if find_acc:
                        find_acc.userDetails()
                except (AccountNotFoundError) as e:
                    print(f'Error: {e}\n')
            else:
                print('Continue with your transaction.\n')
        elif choice == 5:
            print('Thank you for choosing for.')
            break
        else:
            print('Invalid transaction input.\n')