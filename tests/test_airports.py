import allure
from data.payload_data import PayloadData

@allure.feature("Airports Endpoints")
class TestAirports:

    @allure.title("1. Positive: GET all airports")
    def test_get_all_airports_positive(self, client):
        res = client.get_all_airports()
        assert res.status_code == 200
        assert len(res.json()["data"]) > 0

    @allure.title("2. Positive: GET airport by valid ID")
    def test_get_airport_by_id_positive(self, client):
        res = client.get_airport_by_id(PayloadData.VALID_AIRPORT_ID)
        assert res.status_code == 200
        assert res.json()["data"]["id"] == PayloadData.VALID_AIRPORT_ID

    @allure.title("2. Negative: GET airport by invalid ID")
    def test_get_airport_by_id_negative(self, client):
        res = client.get_airport_by_id(PayloadData.INVALID_AIRPORT_ID)
        assert res.status_code == 404

    @allure.title("3. Positive: POST calculate distance valid airports")
    def test_calculate_distance_positive(self, client):
        res = client.calculate_distance(PayloadData.VALID_AIRPORT_ID, PayloadData.SECOND_AIRPORT_ID)
        assert res.status_code == 200
        assert "kilometers" in res.json()["data"]["attributes"]

    @allure.title("3. Negative: POST calculate distance with invalid airport")
    def test_calculate_distance_negative(self, client):
        res = client.calculate_distance(PayloadData.VALID_AIRPORT_ID, PayloadData.INVALID_AIRPORT_ID)
        assert res.status_code == 422