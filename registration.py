def initialize_users():
    return {
        "user1": "password1",
        "user2": "password2",
        "user3": "password3",
        "user4": "password4",
        "user5": "password5",
    }

def add_user(users, username, password):
    if username in users:
        return "Bu girişe sahip bir kullanıcı zaten mevcut."

    users[username] = password
    return users
