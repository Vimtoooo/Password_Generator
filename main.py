import random

num1: int = random.randint(97, 122)
num2: int = random.randint(97, 122)

char1: str = chr(num1); char2 = chr(num2)

rand_char_lower: str = "{}{}".format(char1, char2)

num3: int = random.randint(65, 90)
num4: int = random.randint(65, 90)

char3: str = chr(num3); char4 = chr(num4)

rand_char_upper: str = "{}{}".format(char3, char4)

rand_chars: str = rand_char_lower + rand_char_upper

print(rand_chars)