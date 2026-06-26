a = State("unauthorized")
b = State("authorized")

def login_check(param, password, balance):
    return (param == password, balance, None)

def logout_check(param, password, balance):
    return (True, balance, None)

def deposit_check(param, password, balance):
    return (True, balance + int(param), None)

def withdraw_check(param, password, balance):
    if balance >= int(param):
        return (True, balance - int(param), None)
    return (False, balance, None)

def balance_check(param, password, balance):
    return (True, balance, balance)

transition_table = {
    a: [
        ("login", login_check, b)
    ],
    b: [
        ("logout", logout_check, a),
        ("deposit", deposit_check, b),
        ("withdraw", withdraw_check, b),
        ("balance", balance_check, b)
    ]
}