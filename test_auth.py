import unittest
from auth import authenticate, hash_password, verify_password


class FakeCursor:
    def __init__(self, result):
        self.result = result
        self.sql = None
        self.params = None
        self.closed = False

    def execute(self, sql, params):
        self.sql, self.params = sql, params

    def fetchone(self):
        return self.result

    def close(self):
        self.closed = True


class FakeConnection:
    def __init__(self, result):
        self.c = FakeCursor(result)

    def cursor(self):
        return self.c


class AuthTests(unittest.TestCase):
    def test_hash_and_verify(self):
        digest = hash_password("my-long-secret")
        self.assertTrue(verify_password("my-long-secret", digest))
        self.assertFalse(verify_password("wrong-password", digest))
        self.assertNotIn("my-long-secret", digest)

    def test_unique_salt(self):
        self.assertNotEqual(hash_password("same-password"), hash_password("same-password"))

    def test_invalid_hash(self):
        self.assertFalse(verify_password("test", "not-a-hash"))

    def test_query_uses_params_and_checks_hash(self):
        connection = FakeConnection((hash_password("real-password"),))
        self.assertTrue(authenticate(connection, "parkadmin", "real-password"))
        self.assertEqual(connection.c.params, ("parkadmin",))
        self.assertIn("%s", connection.c.sql)
        self.assertTrue(connection.c.closed)

    def test_unknown_user(self):
        self.assertFalse(authenticate(FakeConnection(None), "unknown", "anything"))


if __name__ == "__main__":
    unittest.main()
