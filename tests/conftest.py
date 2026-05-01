import pytest
import requests
from data.urls import BASE_URL, Endpoints
from helpers.user_helper import generate_user_data

@pytest.fixture
def user_data():
    return generate_user_data()

@pytest.fixture
def auth_token(user_data):
    # регистрация
    requests.post(f"{BASE_URL}{Endpoints.REGISTER}", json=user_data)
    
    # логин
    login_response = requests.post(f"{BASE_URL}{Endpoints.LOGIN}", json={
        "email": user_data["email"],
        "password": user_data["password"]
    })
    
    return login_response.json().get("accessToken")
