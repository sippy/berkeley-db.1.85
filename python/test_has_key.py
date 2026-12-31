"""Regression tests for the Python type returned by has_key()."""

import os
import tempfile
import unittest

import bsddb185


class HasKeyTests(unittest.TestCase):
    def test_has_key_returns_bool(self):
        for open_db, key in ((bsddb185.btopen, 'key'),
                             (bsddb185.hashopen, 'key'),
                             (bsddb185.rnopen, 1)):
            with self.subTest(open_db=open_db.__name__):
                with tempfile.TemporaryDirectory() as directory:
                    db = open_db(os.path.join(directory, 'test.db'), 'c')
                    try:
                        self.assertIs(db.has_key(key), False)
                        db[key] = 'value'
                        self.assertIs(db.has_key(key), True)
                        del db[key]
                        self.assertIs(db.has_key(key), False)
                    finally:
                        db.close()
                    with self.assertRaises(bsddb185.error):
                        db.has_key(key)


if __name__ == '__main__':
    unittest.main()
