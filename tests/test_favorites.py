import allure
from data.payload_data import PayloadData

@allure.feature("Favorites Endpoints")
class TestFavorites:

    @allure.title("6. Positive & Negative: POST add favorite airport")
    def test_add_favorite(self, client, auth_token):
        client.clear_all_favorites(auth_token)
        
        # Positive
        res = client.add_favorite(PayloadData.VALID_AIRPORT_ID, PayloadData.FAVORITE_NOTE, auth_token)
        assert res.status_code == 201
        
        # Negative (tanpa token)
        res_unauth = client.add_favorite(PayloadData.VALID_AIRPORT_ID, PayloadData.FAVORITE_NOTE)
        assert res_unauth.status_code == 401

    @allure.title("5. Positive & Negative: GET all favorites")
    def test_get_all_favorites(self, client, auth_token):
        # Positive
        res = client.get_all_favorites(auth_token)
        assert res.status_code == 200
        
        # Negative (tanpa token)
        res_unauth = client.get_all_favorites()
        assert res_unauth.status_code == 401

    @allure.title("7 & 8. Positive & Negative: GET & PATCH favorite by ID")
    def test_get_and_update_favorite_by_id(self, client, auth_token):
        client.clear_all_favorites(auth_token)
        created = client.add_favorite(PayloadData.VALID_AIRPORT_ID, PayloadData.FAVORITE_NOTE, auth_token).json()
        fav_id = created["data"]["id"]

        # 7. GET by ID Positive & Negative
        res_get = client.get_favorite_by_id(fav_id, auth_token)
        assert res_get.status_code == 200
        assert client.get_favorite_by_id("99999999", auth_token).status_code == 404

        # 8. PATCH by ID Positive & Negative
        res_patch = client.update_favorite(fav_id, PayloadData.UPDATED_NOTE, auth_token)
        assert res_patch.status_code == 200
        assert res_patch.json()["data"]["attributes"]["note"] == PayloadData.UPDATED_NOTE
        assert client.update_favorite(fav_id, PayloadData.UPDATED_NOTE).status_code == 401

    @allure.title("9 & 10. Positive & Negative: DELETE favorite by ID & clear_all")
    def test_delete_and_clear_favorites(self, client, auth_token):
        client.clear_all_favorites(auth_token)
        fav1 = client.add_favorite(PayloadData.VALID_AIRPORT_ID, "Note 1", auth_token).json()["data"]["id"]
        client.add_favorite(PayloadData.SECOND_AIRPORT_ID, "Note 2", auth_token)

        # 9. DELETE by ID Positive & Negative
        assert client.delete_favorite_by_id(fav1, auth_token).status_code == 204
        assert client.delete_favorite_by_id(fav1, auth_token).status_code == 404

        # 10. DELETE clear_all Negative & Positive
        assert client.clear_all_favorites().status_code == 401
        assert client.clear_all_favorites(auth_token).status_code == 204