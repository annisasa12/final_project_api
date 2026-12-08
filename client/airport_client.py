import requests
from data.payload_data import PayloadData

class AirportClient:
    def __init__(self):
        self.base_url = PayloadData.BASE_URL

    def _auth_header(self, token):
        return {"Authorization": f"Bearer {token}"} if token else {}

    # 1. GET /api/airports
    def get_all_airports(self):
        return requests.get(f"{self.base_url}/airports")

    # 2. GET /api/airports/:id
    def get_airport_by_id(self, airport_id):
        return requests.get(f"{self.base_url}/airports/{airport_id}")

    # 3. POST /api/airports/distance
    def calculate_distance(self, from_id, to_id):
        payload = {"from": from_id, "to": to_id}
        return requests.post(f"{self.base_url}/airports/distance", json=payload)

    # 4. POST /api/tokens
    def generate_token(self, email, password):
        payload = {"email": email, "password": password}
        return requests.post(f"{self.base_url}/tokens", json=payload)

    # 5. GET /api/favorites
    def get_all_favorites(self, token=None):
        return requests.get(f"{self.base_url}/favorites", headers=self._auth_header(token))

    # 6. POST /api/favorites
    def add_favorite(self, airport_id, note="", token=None):
        payload = {"airport_id": airport_id, "note": note}
        return requests.post(f"{self.base_url}/favorites", json=payload, headers=self._auth_header(token))

    # 7. GET /api/favorites/:id
    def get_favorite_by_id(self, favorite_id, token=None):
        return requests.get(f"{self.base_url}/favorites/{favorite_id}", headers=self._auth_header(token))

    # 8. PATCH /api/favorites/:id
    def update_favorite(self, favorite_id, note, token=None):
        payload = {"note": note}
        return requests.patch(f"{self.base_url}/favorites/{favorite_id}", json=payload, headers=self._auth_header(token))

    # 9. DELETE /api/favorites/:id
    def delete_favorite_by_id(self, favorite_id, token=None):
        return requests.delete(f"{self.base_url}/favorites/{favorite_id}", headers=self._auth_header(token))

    # 10. DELETE /api/favorites/clear_all
    def clear_all_favorites(self, token=None):
        return requests.delete(f"{self.base_url}/favorites/clear_all", headers=self._auth_header(token))