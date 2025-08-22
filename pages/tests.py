from django.test import TestCase

class FlatPagesTest(TestCase):
    def test_page1_exists(self):
        response = self.client.get('/page1/')
        self.assertEqual(response.status_code, 200)

    def test_page2_exists(self):
        response = self.client.get('/page2/')
        self.assertEqual(response.status_code, 200)

    def test_secret_requires_login(self):
        response = self.client.get('/secret/')
        self.assertNotEqual(response.status_code, 200)