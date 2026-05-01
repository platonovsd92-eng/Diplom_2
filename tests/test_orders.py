import allure
import requests
from data.urls import BASE_URL, Endpoints
from data.ingredients import VALID_INGREDIENTS, INVALID_HASH

@allure.suite("Создание заказа")
class TestCreateOrder:

    @allure.title("Создание заказа с авторизацией")
    def test_create_order_with_auth(self, auth_token):
        headers = {"Authorization": auth_token}
        payload = {"ingredients": VALID_INGREDIENTS}
        response = requests.post(f"{BASE_URL}{Endpoints.ORDERS}", json=payload, headers=headers)
        
        assert response.status_code == 200
        assert response.json()["success"] is True

    @allure.title("Создание заказа без авторизации")
    def test_create_order_without_auth(self):
        payload = {"ingredients": VALID_INGREDIENTS}
        response = requests.post(f"{BASE_URL}{Endpoints.ORDERS}", json=payload)
        
        assert response.status_code == 200
        assert response.json()["success"] is True

    @allure.title("Создание заказа с ингредиентами")
    def test_create_order_with_ingredients(self, auth_token):
        headers = {"Authorization": auth_token}
        payload = {"ingredients": VALID_INGREDIENTS}
        response = requests.post(f"{BASE_URL}{Endpoints.ORDERS}", json=payload, headers=headers)
        
        assert response.status_code == 200
        assert len(response.json()["order"]["ingredients"]) > 0

    @allure.title("Создание заказа без ингредиентов")
    def test_create_order_without_ingredients(self, auth_token):
        headers = {"Authorization": auth_token}
        payload = {"ingredients": []}
        response = requests.post(f"{BASE_URL}{Endpoints.ORDERS}", json=payload, headers=headers)
        
        assert response.status_code == 400
        assert "Ingredient ids must be provided" in response.json()["message"]

    @allure.title("Создание заказа с неверным хешем ингредиентов")
    def test_create_order_invalid_hash(self, auth_token):
        headers = {"Authorization": auth_token}
        payload = {"ingredients": [INVALID_HASH]}
        response = requests.post(f"{BASE_URL}{Endpoints.ORDERS}", json=payload, headers=headers)
        
        assert response.status_code in [400, 500]
        