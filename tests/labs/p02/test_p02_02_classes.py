import pytest


def test_new_account(impl):
    account = impl.BankAccount("ada")
    assert (account.owner, account.balance, account.history) == ("ada", 0.0, [])
    assert account.bank_name == "Lab Bank"


def test_history_is_per_instance(impl):
    first, second = impl.BankAccount("a"), impl.BankAccount("b")
    first.deposit(5)
    assert second.history == []


def test_deposit_and_withdraw(impl):
    account = impl.BankAccount("ada", 10)
    assert account.deposit(5) == 15
    assert account.withdraw(15) == 0
    assert account.history == [("deposit", 5), ("withdraw", 15)]


@pytest.mark.parametrize("amount", [0, -1])
def test_invalid_amounts(impl, amount):
    account = impl.BankAccount("ada", 10)
    assert impl.BankAccount.is_valid_amount(amount) is False
    with pytest.raises(ValueError):
        account.deposit(amount)
    with pytest.raises(ValueError):
        account.withdraw(amount)
    assert account.balance == 10


def test_overdraft_changes_nothing(impl):
    account = impl.BankAccount("ada", 10)
    with pytest.raises(ValueError):
        account.withdraw(11)
    assert (account.balance, account.history) == (10, [])


def test_balance_is_read_only_and_non_negative(impl):
    with pytest.raises(AttributeError):
        impl.BankAccount("ada").balance = 100
    with pytest.raises(ValueError):
        impl.BankAccount("ada", -1)


def test_from_record_respects_subclasses(impl):
    class Savings(impl.BankAccount):
        pass

    account = Savings.from_record(" ada , 100.5 ")
    assert type(account) is Savings
    assert (account.owner, account.balance) == ("ada", 100.5)


@pytest.mark.parametrize("record", ["ada", "ada,1,2", "ada,abc", "ada,-5"])
def test_from_record_invalid(impl, record):
    with pytest.raises(ValueError):
        impl.BankAccount.from_record(record)


def test_accounts_opened_counts_successes_only(impl):
    class Savings(impl.BankAccount):
        pass

    before = impl.BankAccount.accounts_opened()
    impl.BankAccount("a")
    Savings("b")
    with pytest.raises(ValueError):
        impl.BankAccount("c", -1)
    assert impl.BankAccount.accounts_opened() == before + 2
