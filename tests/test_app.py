import unittest

from app import app


class HelloTests(unittest.TestCase):
    def setUp(self):
        app.config.update(TESTING=True)
        self.client = app.test_client()

    def test_default_greeting(self):
        response = self.client.get("/")
        self.assertEqual(response.status_code, 200)
        self.assertIn("<h1>Hello, World!</h1>", response.get_data(as_text=True))

    def test_custom_greeting_trims_whitespace(self):
        response = self.client.get("/", query_string={"name": "  Purrmission  "})
        self.assertEqual(response.status_code, 200)
        self.assertIn("<h1>Hello, Purrmission!</h1>", response.get_data(as_text=True))

    def test_user_input_is_escaped_in_heading_and_form(self):
        name = '<script>alert("hello")</script>'
        response = self.client.get("/", query_string={"name": name})
        html = response.get_data(as_text=True)
        self.assertEqual(response.status_code, 200)
        self.assertNotIn("<script>", html)
        self.assertIn("&lt;script&gt;alert(&#34;hello&#34;)&lt;/script&gt;", html)
        self.assertNotIn(f'value="{name}"', html)

    def test_invalid_name_returns_explicit_error(self):
        for name in ("", "   ", "a" * 81):
            with self.subTest(name=name):
                response = self.client.get("/", query_string={"name": name})
                self.assertEqual(response.status_code, 400)
                self.assertIn("between 1 and 80", response.get_data(as_text=True))

    def test_maximum_length_name_is_accepted(self):
        response = self.client.get("/", query_string={"name": "a" * 80})
        self.assertEqual(response.status_code, 200)


if __name__ == "__main__":
    unittest.main()
