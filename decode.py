def vigenere_decode(text, key):
    result = ""
    key = key.lower()
    key_index = 0

    for char in text:
        if char.isalpha():
            shift = ord(key[key_index % len(key)]) - 97
            base = ord('A') if char.isupper() else ord('a')

            decoded_char = chr((ord(char) - base - shift) % 26 + base)
            result += decoded_char

            key_index += 1
        else:
            result += char

    return result

file_path = "crypt.txt"

with open(file_path, "r", encoding="utf-8") as file:
    encrypted_text = file.read()

key = "ivonnybonita"

with open("crypt.txt", "w", encoding="utf-8") as file:
    decoded_text = vigenere_decode(encrypted_text, key)
    file.write(decoded_text)

print("\n--- The file has been decrypted ---\n")