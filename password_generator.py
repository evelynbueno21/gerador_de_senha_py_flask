import random
import string

def to_generated_password(size=8):
    if size <= 0:
        return "O tamanho da senha deve ser maior que zero"

    capital_letters = string.ascii_uppercase
    lowercase_letters = string.ascii_lowercase
    numbers = string.digits
    simbols = string.punctuation

    all_characters = capital_letters + lowercase_letters + numbers + simbols

    password = [
        random.choice(capital_letters),
        random.choice(lowercase_letters),
        random.choice(numbers),
        random.choice(simbols)
    ]

    
    min_length = len(password)
    if size < min_length:
        
        size = max(size, min_length) 

    for _ in range(size - min_length):
        password.append(random.choice(all_characters))

    random.shuffle(password)

    return "".join(password)