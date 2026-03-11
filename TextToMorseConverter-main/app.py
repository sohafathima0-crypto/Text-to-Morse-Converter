from utils.encrypt import text_to_morse
from utils.decrypt import morse_to_text

print("TEXT ↔ MORSE CODE CONVERTER")
print("1. Text to Morse")
print("2. Morse to Text")

choice = input("Enter choice (1/2): ")

if choice == "1":
    text = input("Enter text: ")
    print("Morse Code:", text_to_morse(text))

elif choice == "2":
    morse = input("Enter morse code: ")
    print("Text:", morse_to_text(morse))

else:
    print("Invalid choice")