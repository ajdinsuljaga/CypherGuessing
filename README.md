# 🔐 Caesar Cipher Encrypter

A simple and interactive command-line application for encrypting and decrypting text using the Caesar Cipher method.

## 📋 About Caesar Cipher

The Caesar Cipher is one of the simplest and most widely known encryption techniques. It works by shifting each letter in the message by a fixed number of positions in the alphabet. For example, with a shift of 3, 'A' becomes 'D', 'B' becomes 'E', and so on.

## ✨ Features

- **Encode Messages**: Encrypt your text with a custom shift value
- **Decode Messages**: Decrypt encrypted messages
- **Input Validation**: Ensures correct user input for encode/decode selection
- **Non-alphabetic Characters**: Preserves spaces, numbers, and punctuation
- **Reusable**: Continue encoding/decoding multiple messages in one session
- **ASCII Art Logo**: Beautiful terminal display

## 🚀 Getting Started

### Prerequisites
- Python 3.x

### Installation

1. Clone the repository:
```bash
git clone https://github.com/yourusername/CypherGuessing.git
cd CypherGuessing
```

2. Run the program:
```bash
python Cypher.py
```

## 📖 Usage

1. Start the program and you'll see the ASCII art logo
2. Choose to **Encode** or **Decode** your message
3. Enter the text you want to process
4. Provide the shift number (1-25)
5. View the result
6. Choose whether to process another message

### Example

```
Type 'Encode' to encrypt, type 'Decode' to decrypt:
encode
Type your message:
hello world
Type the shift number:
3
The encoded text is: khoor zruog
```

## 🔧 How It Works

### Encrypt Function
Shifts each letter forward by the specified number of positions in the alphabet.

### Decrypt Function
Shifts each letter backward by the specified number of positions to reveal the original message.

## 📝 Code Structure

- `display_logo()` - Displays the ASCII art logo
- `encrypt(original_text, shift)` - Encrypts text with given shift
- `decrypt(cipher_text, shift)` - Decrypts text with given shift
- `start()` - Main game loop handler

## 💡 Example Transformations

| Original | Shift | Encrypted |
|----------|-------|-----------|
| hello    | 1     | ifmmp     |
| world    | 5     | btwqi     |
| cipher   | 13    | pvcure    |

## 📚 Learning Outcomes

This project demonstrates:
- User input validation
- String manipulation in Python
- Loop control and conditionals
- Function definitions and reusability
- Modular arithmetic for character shifting

## 🤝 Contributing

Feel free to fork this repository and submit pull requests with improvements!

## 📄 License

This project is open source and available under the MIT License.

## 👨‍💻 Author

Created as a learning project for Python fundamentals.

---

**Note**: This cipher is for educational purposes only. It is not secure for protecting sensitive information. For real security, use modern encryption standards like AES.
