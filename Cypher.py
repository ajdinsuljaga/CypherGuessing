def display_logo():
    """Display a Caesar Cipher ASCII art logo"""
    logo = """
    ╔════════════════════════════════════════════════════╗
    ║                                                    ║
    ║    ██████╗██╗██████╗ ██╗  ██╗███████╗██████╗      ║
    ║   ██╔════╝██║██╔══██╗██║  ██║██╔════╝██╔══██╗     ║
    ║   ██║     ██║██████╔╝███████║█████╗  ██████╔╝     ║
    ║   ██║     ██║██╔═══╝ ██╔══██║██╔══╝  ██╔══██╗     ║
    ║   ╚██████╗██║██║     ██║  ██║███████╗██║  ██║     ║
    ║    ╚═════╝╚═╝╚═╝     ╚═╝  ╚═╝╚══════╝╚═╝  ╚═╝     ║
    ║                                                    ║
    ║           Shift your text with Caesar             ║
    ║                                                    ║
    ╚════════════════════════════════════════════════════╝
    """
    print(logo)

game_over = False
alphabet = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']

def encrypt(original_text, shift):
    cipher_text = ""
    for letter in original_text:  
        if letter in alphabet:
            shifted_index = (alphabet.index(letter) + shift) % 26
            cipher_text += alphabet[shifted_index]
        else:
            cipher_text += letter
    return cipher_text

def decrypt(cipher_text, shift):
    original_text = ""
    for letter in cipher_text:    
        if letter in alphabet:
            shifted_index = (alphabet.index(letter) - shift) % 26
            original_text += alphabet[shifted_index]
        else:
            original_text += letter
    return original_text

def start():    
    while True:
        direction = input("Type 'Encode' to encrypt, type 'Decode' to decrypt:\n").lower()
        if direction == "encode" or direction == "decode":
            break
        print("Please enter 'encode' or 'decode'!")
    
    text = input("Type your message:\n").lower()
    shift = int(input("Type the shift number:\n"))

    if direction == "encode":
        encrypted_message = encrypt(text, shift)
        print(f"The encoded text is: {encrypted_message}")
    else:
        decrypted_message = decrypt(text, shift)
        print(f"The decoded text is: {decrypted_message}")

#main program
display_logo()
while not game_over:
    start()      
    while True:
        option = input("Do you need it again? (y/n)").lower()
        if option == "y"
            break
        elif option == "n":
            print("Thank you for using Cypher Encrypter.")
            game_over = True
            break
        else:
            print("Please enter correct input '(y/n)'!")





