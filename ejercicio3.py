class DatabaseConnection:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super(DatabaseConnection, cls).__new__(cls)
            cls._instance._data = {}
        return cls._instance

    def add_user(self, identifier, password):
        self._data[identifier] = {"password": password}

    def get_user(self, identifier):
        return self._data.get(identifier)

    def all_users(self):
        return self._data

    def reset(self):
        self._data = {}
        DatabaseConnection._instance = None

class EmailAuth:
    def __init__(self, email, password):
        self.email = email
        self.password = password

class UsernameAuth:
    def __init__(self, username, password):
        self.username = username
        self.password = password

class AuthAdapter:
    def __init__(self, auth_object):
        self.identifier = getattr(auth_object, 'email', getattr(auth_object, 'username', None))
        self.password = auth_object.password

class PasswordValidator:
    def validate(self, password):
        raise NotImplementedError

class WeakValidator(PasswordValidator):
    def validate(self, password):
        return len(password) >= 4

class MediumValidator(PasswordValidator):
    def validate(self, password):
        return len(password) >= 6 and any(c.isdigit() for c in password)

class StrongValidator(PasswordValidator):
    def validate(self, password):
        return (
            len(password) >= 8 and
            any(c.isdigit() for c in password) and
            any(c.isupper() for c in password) and
            any(c in "!@#$%^&*" for c in password)
        )

db = DatabaseConnection()

user1 = EmailAuth("cgp4762@gmail.com", "CualquierContraseña")
user2 = UsernameAuth("CrasherG4", "OtraCualquierContraseña")

adapter1 = AuthAdapter(user1)
adapter2 = AuthAdapter(user2)

validator = StrongValidator()

if validator.validate(adapter1.password):
    db.add_user(adapter1.identifier, adapter1.password)

if validator.validate(adapter2.password):
    db.add_user(adapter2.identifier, adapter2.password)

print(db.all_users())