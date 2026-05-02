# Тестовые данные для негативных сценариев

class InvalidUserData:
    WITHOUT_EMAIL = {
        "password": "test123",
        "name": "noname"
    }
    
    WITHOUT_PASSWORD = {
        "email": "test@test.ru",
        "name": "noname"
    }
    
    WITHOUT_NAME = {
        "email": "test@test.ru",
        "password": "test123"
    }

    INVALID_LOGIN = {
        "email": "wrong@test.ru",
        "password": "wrongpass"
    }
    