import unittest
from auth_service import register_user, users

class TestRegistration(unittest.TestCase):
    def setUp(self):
        users.clear()

    def test_register_new_user(self):
        user = register_user("a@b.com", "secret123")
        self.assertFalse(user["verified"])

    def test_duplicate_email_rejected(self):
        register_user("a@b.com", "secret123")
        with self.assertRaises(ValueError):
            register_user("a@b.com", "other")

if __name__ == "__main__":
    unittest.main()