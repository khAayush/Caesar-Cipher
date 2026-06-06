# Student Name: Aayush Khatiwada
#  Student Id: 2407726

# Import Modular Files
import os

# Declare global variable
global shift

# Implement first function
def welcome() -> None:
    '''Prints the welcome message to the user.'''

    print('Welcome to the Caesar Cipher\nThis program encrypts and decrypts text with the Caesar Cipher.')


# Implement Second Function
def enter_message() -> (str, str, int):
    '''Prompts the user to determine the mode of conversion, message to encrypt or decrypt and the shift value.'''
    mode = input("Select a mode to continue (e) Encrypt (d) Decrypt: ").lower()

    # Validate the mode
    while mode not in 'ed':
        mode = input("Invalid Mode.\nSelect a mode to continue (e) Encrypt (d) Decrypt: ").lower()
    
        if mode == 'e':
            message = input("What message would you like to encrypt: ").upper()
        else:
            message = input("What message would you like to decrypt: ").upper()
    shift = input("Enter a shift number: ")

    while not shift.isnumeric():
        shift = input("Invalid Shift\nEnter a shift number: ")
    
    return (mode, message, int(shift))


# Implement Third Function
def encrypt(word: str, shift: int) -> str:
    '''Encrypts the plain text using caesar cipher method.'''
    word = word.upper()
    encrypted = ""
    for ch in word:
        if ch.isalpha():
            shifted = ord(ch) + (shift % 26)
            if shifted > ord('Z'):
                shifted -= 26
            encrypted += chr(shifted)
        else:
            encrypted += ch

    return encrypted


# Implement Forth Function
def decrypt(word: str, shift: int) -> str:
    '''Decrypts the plain text using caesar cipher method.'''
    decrypted = ""
    for ch in word:
        if ch.isalpha():
            shifted = ord(ch) - (shift % 26)
            if shifted < ord('A'):
                shifted += 26
            decrypted += chr(shifted)
        else:
            decrypted += ch

    return decrypted


# Implement Fifth Function
def process_file(file_name: str, mode: str) -> list[str]:
    '''Performs encryption or decryption on given file based on selected mode'''
    processed_msgs = []
    if mode == 'e':
        with open(file_name, 'r') as file:
            for line in file:
                line = line.strip('\n')
                processed_msgs.append(encrypt(line, shift)) 
    else:
        with open(file_name, 'r') as file:
            for line in file:
                line = line.strip('\n')
                processed_msgs.append(decrypt(line, shift))

    return processed_msgs


# Implement Sixth Function
def is_file(file_name: str):
    '''Checks if the given file name exists in present directory or not.'''
    return os.path.exists(file_name)


# Implement Seventh Function
def write_messages(messages: list[str]):
    '''Writes the encrypted/decrypted message in a text file.'''
    with open('results.txt', 'w') as write_file:
        for message in messages:
            write_file.write(message + '\n')


#Implement Eighth Function
def message_or_file() -> (str, str, str):
    '''Provides file method or console method for encrypting/decrypting and prompts for necessary inputs accordingly.'''
    global shift
    mode = input("Would you like to encrypt (e) or decrypt (d): ").lower()
    message = None
    file_name = None

    while mode not in 'ed':
        mode = input("Invalid Mode\nWould you like to encrypt (e) or decrypt (d): ").lower()
    
    inp = input("Would you like to read from a file (f) or the console (c): ").lower()

    while inp not in 'fc':
        inp = input("Invalid Choice\nWould you like to read from a file (f) or the console (c): ").lower()
    
    if inp == 'f':
        file_name = input("Enter a file name: ")
        while not is_file(file_name):
            file_name = input("Invalid Filename\nEnter a file name: ")
    else:
        if mode == 'e':
            message = input("What message would you like to encrypt: ").upper()
        else:
            message = input("What message would you like to decrypt: ").upper()
        
    shift = input("Enter a shift number: ")

    while not shift.isnumeric():
        shift = input("Enter a shift number: ")
    
    shift = int(shift)
    
    return (mode, message, file_name)


# Implement main function to connect all previously defined function
def main() -> None:
    '''Performs the main operation of program like invoking functions and allowing user to re-use the program without quitting.'''
    welcome()
    repeat = True
    while repeat:
        global shift
        mode, message, file_name = message_or_file()

        if message != None:
            if mode == 'e':
                print(encrypt(message, shift))
            else:
                print(decrypt(message, shift))
        else:
            processed = process_file(file_name, mode)
            write_messages(processed)
            print("Output Written to results.txt")
        
        #Ask user if they want to keep using the program
        quit_p = str(input("Would you like to encrypt or decrypt another message (y/n): ")).lower()

        while quit_p not in 'yn':
            quit_p = str(input("Invalid Choice.\nWould you like to encrypt or decrypt another message (y/n): ")).lower()
        
        if quit_p == 'n':
            repeat = False
            print("Thank you for using Caesar Cipher. Goodbye!")


main()