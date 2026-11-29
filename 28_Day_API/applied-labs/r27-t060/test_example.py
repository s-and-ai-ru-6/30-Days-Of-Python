import unittest
from unittest.mock import patch
import example


class TestItemsHttpContract(unittest.TestCase):
    def test_post_valid_item_returns_201_and_get_lists_it(self):
        store = []
        post_res = example.handle_items_request("POST", "/items", body='{"name": "pen"}', store=store)
        self.assertEqual(post_res["status"], 201)
        self.assertEqual(post_res["body"]["item"], {"id": 1, "name": "pen"})

        get_res = example.handle_items_request("GET", "/items", store=store)
        self.assertEqual(get_res["status"], 200)
        self.assertEqual(get_res["body"]["items"], [{"id": 1, "name": "pen"}])

    def test_malformed_json_returns_400(self):
        store = []
        res = example.handle_items_request("POST", "/items", body="{not_valid_json", store=store)
        self.assertEqual(res["status"], 400)
        self.assertEqual(res["body"]["error"], "malformed_json")
        self.assertEqual(store, [])

    def test_unsupported_method_returns_405(self):
        store = []
        res = example.handle_items_request("DELETE", "/items", store=store)
        self.assertEqual(res["status"], 405)
        self.assertEqual(res["body"]["error"], "method_not_allowed")

    def test_regression_on_decisive_post_status_condition(self):
        # Passes on the real implementation (201)
        real_res = example.handle_items_request("POST", "/items", body='{"name": "book"}', store=[])
        self.assertEqual(real_res["status"], 201)

        # One-line mutant (CREATED_STATUS = 200) must fail the decisive 201 contract
        with patch.object(example, "CREATED_STATUS", 200):
            mutant_res = example.handle_items_request("POST", "/items", body='{"name": "book"}', store=[])
            self.assertNotEqual(mutant_res["status"], 201)


if __name__ == "__main__":
    unittest.main()
