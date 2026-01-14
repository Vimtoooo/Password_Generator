import random

num1: int = random.randint(97, 122)
num2: int = random.randint(97, 122)
num3: int = random.randint(65, 90)
num4: int = random.randint(65, 90)
num5: int = random.randint(48, 57)
num6: int = random.randint(48, 57)
num7: int = random.randint(33, 47)
num8: int = random.randint(33, 47)

char1: str = chr(num1); char2 = chr(num2)
char3: str = chr(num3); char4 = chr(num4)
char5: str = chr(num5); char6 = chr(num6)
char7: str = chr(num7); char8 = chr(num8)

list_random_chars: list[str] = [char1, char2, char3, char4, char5, char6, char7, char8]
len_random_chars: int = len(list_random_chars)

final_password: str = ""

for _ in range(len_random_chars):
    rand_char: str = random.choice(list_random_chars)
    final_password += rand_char
    list_random_chars.remove(rand_char)

print(final_password)