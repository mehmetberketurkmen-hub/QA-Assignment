import unittest
from validator import RegistrationValidator

class TestRegistrationValidator(unittest.TestCase):

    # Setup metodu (Her testten önce taze bir sistem hazırlar)
    def setUp(self):
        self.validator = RegistrationValidator()

    # Teardown metodu (Her testten sonra hafızayı temizler)
    def tearDown(self):
        self.validator = None

    # 1. Her şeyin doğru olduğu geçerli kayıt (EP)
    def test_valid_registration(self):
        self.assertTrue(self.validator.validate_registration("Berke", "Türkmen", "berke@test.com", "01/01/2000", "Password123", "Password123"))

    # 2. Ad boş bırakıldığında (EP)
    def test_empty_first_name(self):
        self.assertFalse(self.validator.validate_registration("", "Türkmen", "berke@test.com", "01/01/2000", "Password123", "Password123"))

    # 3. Soyad sadece boşluk (EP)
    def test_whitespace_last_name(self):
        self.assertFalse(self.validator.validate_registration("Berke", "   ", "berke@test.com", "01/01/2000", "Password123", "Password123"))

    # 4. Email'de @ eksik (EP)
    def test_email_missing_at(self):
        self.assertFalse(self.validator.validate_registration("Berke", "Türkmen", "berketest.com", "01/01/2000", "Password123", "Password123"))

    # 5. Email'de nokta eksik (EP)
    def test_email_missing_dot(self):
        self.assertFalse(self.validator.validate_registration("Berke", "Türkmen", "berke@testcom", "01/01/2000", "Password123", "Password123"))

    # 6. Şifre 7 karakter (BVA - Sınırın Altı)
    def test_password_length_seven(self):
        self.assertFalse(self.validator.validate_registration("Berke", "Türkmen", "berke@test.com", "01/01/2000", "Pass123", "Pass123"))

    # 7. Şifre 8 karakter (BVA - Sınırın Kendisi)
    def test_password_length_eight(self):
        self.assertTrue(self.validator.validate_registration("Berke", "Türkmen", "berke@test.com", "01/01/2000", "Pass1234", "Pass1234"))

    # 8. Şifre 9 karakter (BVA - Sınırın Üstü)
    def test_password_length_nine(self):
        self.assertTrue(self.validator.validate_registration("Berke", "Türkmen", "berke@test.com", "01/01/2000", "Pass12345", "Pass12345"))

    # 9. Şifreler eşleşmiyor (EP)
    def test_passwords_do_not_match(self):
        self.assertFalse(self.validator.validate_registration("Berke", "Türkmen", "berke@test.com", "01/01/2000", "Password123", "Different456"))

    # 10. Doğum tarihi 10 karakterden kısa (EP)
    def test_dob_too_short(self):
        self.assertFalse(self.validator.validate_registration("Berke", "Türkmen", "berke@test.com", "01/01/200", "Password123", "Password123"))

    # 11. Doğum tarihi 10 karakterden uzun (EP)
    def test_dob_too_long(self):
        self.assertFalse(self.validator.validate_registration("Berke", "Türkmen", "berke@test.com", "01/01/20000", "Password123", "Password123"))

    # 12. Ad Null gönderilirse (EP)
    def test_none_first_name(self):
        self.assertFalse(self.validator.validate_registration(None, "Türkmen", "berke@test.com", "01/01/2000", "Password123", "Password123"))

    # 13. Şifre Null gönderilirse (EP)
    def test_none_password(self):
        self.assertFalse(self.validator.validate_registration("Berke", "Türkmen", "berke@test.com", "01/01/2000", None, "Password123"))

    # 14. Email Null gönderilirse (EP)
    def test_none_email(self):
        self.assertFalse(self.validator.validate_registration("Berke", "Türkmen", None, "01/01/2000", "Password123", "Password123"))

    # 15. Büyük harfli geçerli Email (EP)
    def test_uppercase_email(self):
        self.assertTrue(self.validator.validate_registration("Berke", "Türkmen", "BERKE@TEST.COM", "01/01/2000", "Password123", "Password123"))

if __name__ == '__main__':
    unittest.main(verbosity=2)