import unittest
from unittest.mock import patch

from fastapi import HTTPException
from sqlalchemy.exc import OperationalError

import main


class LazyDatabaseStartupTests(unittest.TestCase):
    def test_00_import_does_not_initialize_database(self):
        self.assertFalse(main._DB_INITIALIZED)

    def test_10_health_endpoint_does_not_need_database(self):
        self.assertFalse(main._DB_INITIALIZED)
        result = main.health()
        self.assertEqual(result["status"], "healthy")
        self.assertEqual(result["service"], "mzigo-api")
        self.assertFalse(main._DB_INITIALIZED)

    def test_20_database_initializes_on_first_explicit_request(self):
        main.ensure_database_ready()
        self.assertTrue(main._DB_INITIALIZED)
        self.assertTrue(main.Base.metadata.tables)

    def test_30_database_errors_during_endpoint_are_returned_as_503(self):
        class FakeSession:
            rolled_back = False
            closed = False

            def rollback(self):
                self.rolled_back = True

            def close(self):
                self.closed = True

        fake = FakeSession()
        with patch.object(main, "_DB_INITIALIZED", True), patch.object(
            main, "SessionLocal", return_value=fake
        ):
            dependency = main.get_db()
            self.assertIs(next(dependency), fake)
            with self.assertRaises(HTTPException) as caught:
                dependency.throw(
                    OperationalError("SELECT 1", {}, Exception("database offline"))
                )

        self.assertEqual(caught.exception.status_code, 503)
        self.assertTrue(fake.rolled_back)
        self.assertTrue(fake.closed)


if __name__ == "__main__":
    unittest.main()
