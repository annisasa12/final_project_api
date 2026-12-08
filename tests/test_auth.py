import allure
from data.payload_data import PayloadData

@allure.feature("Authentication Endpoints")
class TestAuth:

    @allure.title("4. Positive: POST generate token with valid credentials")
    def test_generate_token_positive(self, client):
        res = client.generate_token(PayloadData.VALID_EMAIL, PayloadData.VALID_PASSWORD)
        assert res.status_code == 200
        assert "token" in res.json()

    @allure.title("4. Negative: POST generate token with invalid password")
    def test_generate_token_negative(self, client):
        res = client.generate_token(PayloadData.VALID_EMAIL, PayloadData.INVALID_PASSWORD)
        assert res.status_code == 401