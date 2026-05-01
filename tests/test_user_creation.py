import allure
import requests
from data.urls import BASE_URL, Endpoints
from helpers.user_helper import generate_user_data

BASE_URL = BASE_URL

@allure.suite("Создание пользователя")
class TestUserCreation:

    @allure.title("Создать уникального пользователя")
    def test_create_unique_user(self):
        user = generate_user_data()
        response = requests.post(f"{BASE_URL}{Endpoints.REGISTER}", json=user)
        
        assert response.status_code == 200
        assert response.json()["success"] is True

    @allure.title("Создать пользователя, который уже зарегистрирован")
    def test_create_existing_user(self, user_data):
        requests.post(f"{BASE_URL}{Endpoints.REGISTER}", json=user_data)
        response = requests.post(f"{BASE_URL}{Endpoints.REGISTER}", json=user_data)
        
        assert response.status_code == 403
        assert response.json()["message"] == "User already exists"

    @allure.title("Создать пользователя без email")
    def test_create_user_no_email(self):
        user = {
            "password": "test123",
            "name": "noname"
        }
        response = requests.post(f"{BASE_URL}{Endpoints.REGISTER}", json=user)
        
        assert response.status_code == 403
        assert "required fields" in response.json()["message"]

    @allure.title("Создать пользователя без password")
    def test_create_user_no_password(self):
        user = {
            "email": "test@test.ru",
            "name": "noname"
        }
        response = requests.post(f"{BASE_URL}{Endpoints.REGISTER}", json=user)
        
        assert response.status_code == 403
        assert "required fields" in response.json()["message"]

    @allure.title("Создать пользователя без name")
    def test_create_user_no_name(self):
        user = {
            "email": "test@test.ru",
            "password": "test123"
        }
        response = requests.post(f"{BASE_URL}{Endpoints.REGISTER}", json=user)
        
        assert response.status_code == 403
        assert "required fields" in response.json()["message"]
        