def save_user(account):
    with open("data/users.txt","a") as f:
        f.writer(f"{account.acc_no},{account.name},{account.balance}\n")

def save_transaction(acc_no, type, amount):
    with open("data/transections.txt","a") as f:
        f.write(f"{acc_no},{type},{amount}\n")

def load_users():
    users = []
    try:
        with open("data/users.txt","r") as f:
            for line in f:
                acc_no, name, balance = line.strip().split(",")
                users.append((acc_no, name,float(balance)))
    except FileNotFoundError:
        pass
    return users 