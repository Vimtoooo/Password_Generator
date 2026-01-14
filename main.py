import random

num1: int = random.randint(97, 122)
num2: int = random.randint(97, 122)

char1: str = chr(num1); char2 = chr(num2)

rand_char_lower: str = "{}{}".format(char1, char2)

num3: int = random.randint(65, 90)
num4: int = random.randint(65, 90)

char3: str = chr(num3); char4 = chr(num4)

rand_char_upper: str = "{}{}".format(char3, char4)

num5: int = random.randint(48, 57)
num6: int = random.randint(48, 57)

char5: str = chr(num5); char6 = chr(num6)

rand_char_nums: str = "{}{}".format(char5, char6)

num7: int = random.randint(33, 47)
num8: int = random.randint(33, 47)

char7: str = chr(num7); char8 = chr(num8)

rand_char_symbol: str = "{}{}".format(char7, char8)

rand_chars: str = rand_char_lower + rand_char_upper + rand_char_nums + rand_char_symbol

print(rand_chars)