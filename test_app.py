import unittest
import json
from app import app

class TestAppRoutes(unittest.TestCase):

    def setUp(self):
        self.app = app.test_client()
        self.app.testing = True

    def test_index_route(self):
        response = self.app.get('/')
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'<title>', response.data)  # Check if HTML content is returned

    def test_get_movies(self):
        response = self.app.get('/api/movies')
        self.assertEqual(response.status_code, 200)
        self.assertIsInstance(json.loads(response.data), list)  # Check if response is a list

    def test_add_movie(self):
        new_movie = {"title": "Test Movie", "director": "Test Director"}
        response = self.app.post('/api/movies', json=new_movie)
        self.assertEqual(response.status_code, 201)
        self.assertIn("id", json.loads(response.data))  # Check if ID is assigned

    def test_add_movie_invalid(self):
        response = self.app.post('/api/movies', data="Invalid Data")
        self.assertEqual(response.status_code, 400)  # Expecting bad request

    def test_delete_movie(self):
        # Add a movie first to delete
        new_movie = {"title": "Delete Test Movie", "director": "Test Director"}
        add_response = self.app.post('/api/movies', json=new_movie)
        movie_id = json.loads(add_response.data)['id']

        # Delete the movie
        delete_response = self.app.delete(f'/api/movies/{movie_id}')
        self.assertEqual(delete_response.status_code, 204)

    def test_delete_movie_invalid(self):
        response = self.app.delete('/api/movies/9999')  # Non-existent ID
        self.assertEqual(response.status_code, 204)  # Should still return 204

    def test_directors_route(self):
        response = self.app.get('/directors')
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'<title>', response.data)  # Check if HTML content is returned

    def test_search_movies(self):
        response = self.app.get('/api/search?query=test')
        self.assertEqual(response.status_code, 200)
        self.assertIsInstance(json.loads(response.data), list)  # Check if response is a list

    def test_search_movies_no_query(self):
        response = self.app.get('/api/search')
        self.assertEqual(response.status_code, 200)
        self.assertIsInstance(json.loads(response.data), list)  # Check if response is a list

if __name__ == '__main__':
    unittest.main()
