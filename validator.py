# Bu sınıf kullanıcı kayıt işlemlerinin doğrulaması için yazılmıştır.
class RegistrationValidator:
    def validate_registration(self, first_name, last_name, email, dob, password, confirm_password):
        
        
        if first_name is None or not str(first_name).strip() or last_name is None or not str(last_name).strip():
            return False
            
        
        if email is None or "@" not in str(email) or "." not in str(email):
            return False
            
        
        if password is None or len(str(password)) < 8:
            return False
            
        
        if password != confirm_password:
            return False
            
        
        if dob is None or len(str(dob)) != 10:
            return False
            
        return True # Tüm kuralları geçerse kayıt başarılı!