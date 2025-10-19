import random
import string

def generate_password(length=12, use_digits=True, use_symbols=True):
    letters = string.ascii_letters
    digits = string.digits if use_digits else ""
    symbols = string.punctuation if use_symbols else ""
    
    all_chars = letters + digits + symbols
    
    if not all_chars:
        raise ValueError("Трябва да избереш поне един тип символи!")

    password = "".join(random.choice(all_chars) for _ in range(length))
    return password

# Пример за използване:
if __name__ == "__main__":
    print("🔐 Генератор на пароли 🔐")
    length = int(input("Въведи дължина на паролата: "))
    include_digits = input("Да включва цифри? (y/n): ").lower() == "y"
    include_symbols = input("Да включва специални символи? (y/n): ").lower() == "y"
    
    password = generate_password(length, include_digits, include_symbols)
    print(f"✅ Твоята нова парола е: {password}")
