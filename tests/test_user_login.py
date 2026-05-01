import allure
import requests
from data.urls import BASE_URL, Endpoints

@allure.suite("Логин пользователя")
class TestUserLogin:

    @allure.title("Вход под существующим пользователем")
    def test_login_existing_user(self, user_data):
        requests.post(f"{BASE_URL}{Endpoints.REGISTER}", json=user_data)
        
        payload = {
            "email": user_data["email"],
            "password": user_data["password"]
        }
        response = requests.post(f"{BASE_URL}{Endpoints.LOGIN}", json=payload)
        
        assert response.status_code == 200
        assert response.json()["success"] is True
        assert "accessToken" in response.json()

    @allure.title("Вход с неверным логином и паролем")
    def test_login_invalid_credentials(self):
        payload = {
            "email": "wrong@test.ru",
            "password": "wrongpass"
        }
        response = requests.post(f"{BASE_URL}{Endpoints.LOGIN}", json=payload)
        
        assert response.status_code == 401
        assert response.json()["message"] == "email or password are incorrect"
        