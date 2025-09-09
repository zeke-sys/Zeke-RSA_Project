# File: main.py
# This demonstration allows the user to input custom prime numbers or use default ones, generates keys, and encrypts/decrypts messages.
# It also includes functions for converting text to ASCII values and vice versa, as well as encoding and decoding messages.

from rsa import (
    Find_Public_Key_e, 
    Find_Private_Key_d, 
    Convert_Text, 
    #Convert_Num, 
    Encode, 
    Decode, # Importing necessary functions from rsa module
    factorize
)

def main(): # Main function to run the RSA encryption and decryption demo
    print("RSA Encryption and Decryption Demo")
    print("This is a simple demonstration of RSA encryption, decryption, and code-breaking using Python.")
    print("----------------------------------------------------------------------------")
    
    print("Select an option:")
    print("1. Encrypt a message")
    print("2. Decrypt a message")
    print("3. Break RSA by factoring n")
    choice = input("Enter your choice (1, 2, 3): ").strip()
    
    if choice == '1':
        #Key generation parameters
        use_custom_primes = input("Do you want to use custom prime numbers? (y/n): ").strip().lower()

        if use_custom_primes == 'y': # User chooses to input custom prime numbers
            print("You will need two distinct prime numbers (p and q) to generate your keys.")
            try: # Input validation for prime numbers
                p = int(input("Enter the first prime number (p): "))
                q = int(input("Enter the second prime number (q): "))
                if p == q:
                    raise ValueError("p and q must be distinct prime numbers.")
            except ValueError as e: # Catching any value errors during input
                # If input is invalid, print an error message and exit the function
                print(f"Invalid input: {e}")
                return  # Exit if invalid input
                    
            n = p * q # Calculate the modulus n
            phi = (p - 1) * (q - 1)
            print(f"Computed phi (φ) = (p-1)(q-1) = {phi}") # Calculate Euler's totient function
            #print("Debug: phi =", phi, "| type:", type(phi)) # Debugging output for phi

            n, e = Find_Public_Key_e(p, q) # Find a suitable public exponent e. Would be cleaner to return e directly but keeping n for consistency
            d = Find_Private_Key_d(e, p, q) # Find the private exponent d using the public exponent e

            print(f"\n Your Public Key (n, e) is: (n={n}, e={e})") # Display the public key
            print(f"\n Your Private Key (n, d) is: (n={n}, d={d})") # Display the private key
            print("Public and private keys have been generated successfully! Proceeding to encryption...")

        else:
            print("\nEnter your classmate's public key (n, e) to send them a message.") # User chooses to use a classmate's public key
            n = int(input("Enter the modulus (n): "))
            e = int(input("Enter the public exponent (e): "))
            d = None # This will be calculated later for decryption

            print("Public key accepted! Proceeding to encryption...")

        # Message input
        message = input("Enter the message you want to encrypt: ")

        # Convert message to ASCII values
        ascii_values = Convert_Text(message) # Convert the message to a list of ASCII values
        print(f"\nThe ASCII values of the message '{message}' are: {ascii_values}") # Display the ASCII values of the message

        # Encoding using public key e
        print("\nEncrypting using FME() and Convert_Text() functions...")
        cipher_text = Encode(n, e, message) # Encrypt the message using the public key
        print(f"\nThe encrypted message (cipher text) is: {cipher_text}") # Display the encrypted message
        print("You can now send this cipher text to your classmate.") # Indicate that the user can send the cipher text

    elif choice == '2':
        print("\nEnter the values required to decrypt a message.")
        # Prompt user for decryption parameters
        n = int(input("Enter the modulus (n): "))
        d = int(input("Enter the private exponent (d): "))
        cipher_input = input("Enter the encrypted message (cipher text) as a list of integers separated by commas: ")

        try: # input validation
            cipher_text = list(map(int, cipher_input.split(',')))
        except ValueError: # catching errors
            print("Invalid cipher input. Ensure it's a list of integers separated by commas.")
            return
        
        # Decoding using private key d
        print("\nDecrypting using FME() and Convert_Num() functions...")
        decrypted_message = Decode(n, d, cipher_text)
        print(f"\nThe decrypted message is: {decrypted_message}")
        
    elif choice == '3':
        print("\nAttempting to break RSA encryption by factoring n...")
        try:
            n = int(input("Enter the RSA modulus (n): ")) # prompting user for n
        except ValueError:
            print("Invalid input. Please enter an integer.")
            return
        
        p = factorize(n)
        print("\nAttempting to find smallest factor...")
        print(f"The smallest factor p is {p}")
        if p: # if p is found, proceed to finding q
            q = n // p
            print(f"\nFactors of {n} are {p} and {q}")
        else:
            print("\nNo factor found (n may be prime or too large for brute force).") # if p is not found
        
        # Decrypting after we find p and q by finding e, then d, and then decrypt
        # Prompt user for public exponent e and cipher text to attempt decryption
        try:
            e = int(input("Enter the public exponent (e): "))
            cipher_input = input("Enter the encrypted message (cipher text) as a list of integers separated by commas: ")
            cipher_text = list(map(int, cipher_input.split(',')))
        except ValueError:
            print("Invalid input. Please enter integers where required.")
            return

        # Compute phi and private key d
        phi = (p - 1) * (q - 1)
        d = Find_Private_Key_d(e, p, q)
        print(f"\nComputed phi (φ) = {phi}")
        print(f"Recovered private key d = {d}")

        # Attempt decryption
        decrypted_message = Decode(n, d, cipher_text)
        print(f"\nThe decrypted message is: {decrypted_message}")

    else: # letting user know they need to enter 1, 2 , or 3 for the program to work
        print("Invalid choice. Please select 1, 2, or 3.")

    print("\nThank you for using Zeke's RSA Encryption, Decryption, and Code-Breaking Tool!")

if __name__ == "__main__":  # Ensuring the main function runs only when this script is executed directly
    main()  # Calling the main function to start the demo

# End of main.py