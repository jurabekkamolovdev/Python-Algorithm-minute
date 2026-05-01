def convert_to_float(s):
    if s.count('.') > 1 or s.count('-') > 1: # . yoki - lar 1 tadan ko'p bo'lsa error qaytaraman
        print("ERROR")
        return
    if '-' in s and s.index('-') != 0: # - bor stringimda - boshiad kelmasa error qaytaraman
        print("ERROR")
        return
    
    is_negative = s.startswith('-')   # manfiy bo'lsa o'zgaruvchiga saqlab ketaman
    if is_negative:
        s = s[1:]  # manfiydan belgini tashlab ketish
    

    parts = s.split('.')   # Nuqta bo'yicha bo'lib, butun va kasr qismlarni ajrataman
    if len(parts) > 2:
        print("ERROR")
        return
    
    integer_part = parts[0] if parts[0] else '0'
    fractional_part = parts[1] if len(parts) == 2 else '0'
    
    
    if not (integer_part.isdigit() and fractional_part.isdigit()):   # Har bir qism faqat raqamlardan iboratligini tekshirish
        print("ERROR")
        return
    
    int_value = 0               # Butun qismni raqamga o'zgartirish
    for char in integer_part:      
        int_value = int_value * 10 + (ord(char) - ord('0'))
    
    frac_value = 0              # Kasr qismni raqamga o'zgartirish
    power_of_ten = 1
    for char in fractional_part:
        frac_value = frac_value * 10 + (ord(char) - ord('0'))
        power_of_ten *= 10


    result = int_value + (frac_value / power_of_ten)    # Kasr qismni butun qiymatga bo'lish
    
   
    if is_negative:        # Manfiy belgi qo'shish
        result = -result
    
    result *= 2            # qiymatni 2 ga ko'paytirish
    print(f"{result:.3f}")

input_str = input().strip()
convert_to_float(input_str)
