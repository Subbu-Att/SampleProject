import random
# Test Push
async def withdraw(account_id: str, amount: float) -> None:
    if random.random() < 0.2:
        raise Exception("Transient network error on withdraw")
    print(f"[Activity] Withdrawing {amount} from {account_id}")

async def deposit(account_id: str, amount: float) -> None:
    if random.random() < 0.2:
        raise Exception("Transient network error on deposit")
    print(f"[Activity] Depositing {amount} to {account_id}")
