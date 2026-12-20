##This is a Error handling file.

class DepositAmountError(Exception):
    pass

class WithdrawAmountError(Exception):
    pass

class AccountNotFoundError(Exception):
    pass