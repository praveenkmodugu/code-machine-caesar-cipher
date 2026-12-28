ALPHABET = "abcdefghijklmnopqrstuvwxyz"


def main():
    print("Welcome to the Code Machine!")
    message = input("Enter a message: ")
    version = crack(message)
    for i in range(len(version)):
        print(f"Shift {i + 1}: {version[i]}")


def shift_letter(letter, n):
    index_of_letter = ALPHABET.find(letter)
    shifted = n + index_of_letter
    wrap = shifted % 26
    wrapped = ALPHABET[wrap]
    return wrapped


def encode(message, n):
    shifted_string = ""
    for char in message:
        if char in ALPHABET:
            shifted_string += shift_letter(char, n)
        else:
            shifted_string += char
    return shifted_string


def decode(message, n):
    decoded_message = encode(message, -n)
    return decoded_message


def crack(message):
    code_cracker = []
    for i in range(25):
        cracked_message = decode(message, i + 1)
        code_cracker.append(cracked_message)
    return code_cracker


if __name__ == "__main__":
    main()
