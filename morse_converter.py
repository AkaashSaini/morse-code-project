# Importing MorseEncoder class from morsely library
from morsely import MorseEncoder

# Taking input from user
user_input = input("Enter the Code you want to convert into morse code:-")

# Creating object of MorseEncoder
encoder = MorseEncoder()

# Converting user input text into Morse code and printing the result
print(f"Here is you converted Morse Code {encoder.convert_text_to_morse_text(user_input)}")