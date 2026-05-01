class RegistrationValidator:
    def validate_registration(self, first_name, last_name, email, dob, password, confirm_password):
        
        # 1. Ad ve Soyad boş veya 'None' olamaz
        if first_name is None or not str(first_name).strip() or last_name is None or not str(last_name).strip():
            return False
            
        # 2. Email formatı (@ ve . içermeli)
        if email is None or "@" not in str(email) or "." not in str(email):
            return False
            
        # 3. Şifre en az 8 karakter olmalı
        if password is None or len(str(password)) < 8:
            return False
            
        # 4. Şifre ve şifre tekrarı eşleşmeli
        if password != confirm_password:
            return False
            
        # 5. Doğum tarihi 10 karakter olmalı (Örn: 01/01/2000)
        if dob is None or len(str(dob)) != 10:
            return False
            
        return True # Tüm kuralları geçerse kayıt başarılı!