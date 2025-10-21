# Run instructions:
# unittest module is part of the python standard library, so no need to install it.
# requests module can be installed via pip: pip install requests

# If run directly, main will execute the tests.
# test_fetch_user_successfully: Tests fetching user with ID 1, checks for status code 200 and presence of id, name, email fields.
# test_create_new_post: Tests creating a new post, checks for status code 201.
# test_handle_nonexistent_user: Tests fetching a non-existent user (ID 999), checks for status code 404 and empty response body.

import unittest
import requests 

url = "https://jsonplaceholder.typicode.com"

class TestJSONPlaceholderAPI(unittest.TestCase):
    def test_fetch_user_successfully(self):
        # Your implementation here
        request = requests.get(url+"/users/1")
        self.assertEqual(request.status_code, 200)  # status code 200
        self.assertIn("id", request.json()) # id exists
        self.assertIn("name", request.json()) # name exists
        self.assertIn("email", request.json()) # email exists
        
    def test_create_new_post(self):
        # Your implementation here
        data = {
            "title": "test title",
            "body": "test body",
            "userId": 1
        }
        request = requests.post(url+"/posts", json=data)
        self.assertEqual(request.status_code, 201)  # status code 201
        
    def test_handle_nonexistent_user(self):
        # Your implementation here
        request = requests.get(url+"/users/999")
        self.assertEqual(request.status_code, 404)  # status code 404
        self.assertEqual(request.text, "{}")  # empty response body

if __name__ == "__main__":
    unittest.main()