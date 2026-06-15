def encrypt(text, shift):

    result = ""

    for char in text:
        result += chr(ord(char) + shift)

    return result

print(encrypt("HELLO", 3))
