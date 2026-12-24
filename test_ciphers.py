import unittest

from ciphers import (LATIN, RUSSIAN, affine_decrypt, affine_encrypt, atbash,
                     caesar_decrypt, caesar_encrypt)

TEXT = RUSSIAN + RUSSIAN.upper() + LATIN + LATIN.upper() + " Привет, World! 123"


class CiphersTest(unittest.TestCase):
    def test_known_values(self):
        self.assertEqual(caesar_encrypt("Эюя, xyz", 3), "Абв, abc")
        self.assertEqual(atbash("Аё Az"), "Ящ Za")
        self.assertEqual(affine_encrypt("аб ab", 5, 8), "зм in")

    def test_decrypt_returns_original_text(self):
        for shift in range(-40, 41):
            self.assertEqual(caesar_decrypt(caesar_encrypt(TEXT, shift), shift), TEXT)
        self.assertEqual(atbash(atbash(TEXT)), TEXT)
        for a in (1, 5, 7, 17, 25):
            for b in range(35):
                self.assertEqual(affine_decrypt(affine_encrypt(TEXT, a, b), a, b), TEXT)

    def test_bad_affine_key(self):
        for a in (0, 2, 3, 11, 13):
            with self.assertRaises(ValueError):
                affine_encrypt("текст", a, 1)


if __name__ == "__main__":
    unittest.main()
