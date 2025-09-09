# -*- coding: utf-8 -*-
# This is my RSA encryption and decryption program.

# print("This is my RSA encryption and decryption program.")
# -*- coding: utf-8 -*-
# This program implements RSA encryption and decryption using the Fast Modular Exponentiation (FME) method.
# It includes functions for finding the public and private keys, as well as the Euclidean and Extended Euclidean algorithms.

# This function performs Fast Modular Exponentiation (FME) to compute b^n mod m efficiently.
# It uses the binary representation of n to reduce the number of multiplications required.
def FME (b, n, m):
    """Fast Modular Exponentiation"""
    result = 1
    base = b % m   # ensure b is within the modulus

    # create list of powers of 2 (binary representation of n
    powers = []
    exponent = n

    while exponent > 0:
        powers.append(exponent % 2)
        exponent = exponent - (exponent % 2) # subtract the last bit
        if exponent > 0: # if there's still a bit left, halve the exponent
            exponent = exponent / 2 # using floating division to simulate halving

    # iterate over reversed powers list
    for bit in powers:
        if bit == 1:
            result = (result * base) % m
        base = (base * base) % m # squaring the base for the next bit
    
    return int(result) # ensure result is an integer

# print("The result is {}.".format(FME(7, 644, 645)))  # Example usage of FME function, should return 343

#def NOT_FME (b, n, m):
   # """Not Fast Modular Exponentiation"""
    # This function is not efficient for large n, but it works for small values.
    #if n < 0:
        #raise ValueError("n must be non-negative")
    #return (b ** n) % m

 #print("The result is {}.".format(NOT_FME(100, 10000, 645)))  # Example usage of NOT_FME function, should return 436



#print("The result is {}.".format(pow(10, 10000, 645)))  # Example usage of built-in pow function, should return 436

# The above code defines two functions for modular exponentiation: FME and NOT_FME.
# FME is efficient for large exponents, while NOT_FME is a straightforward implementation that
# is not efficient for large values of n. The code also includes example usages of both functions
# and compares the results with Python's built-in pow function.
# The output of the FME function is printed, demonstrating its efficiency.
# The NOT_FME function is also tested, but it is not recommended for large values of n due to its inefficiency.
# The built-in pow function is used for comparison, showing that it can handle large exponents  efficiently.

def Euclidean_Alg(a, b):
    """Euclidean Algorithm to find the greatest common divisor (GCD)"""

# validate that both inputs are positive integers
    if a <= 0 or b <= 0:
        raise ValueError("Inputs must be positive integers.")
        
    # Applying Euclidian algorithm, which repeats until remainder is zero, as seen in the lecture videos
    while b != 0:
        remainder = a % b # Calculating remainder of a divided b
        a = b # moving b to a (next dividend)
        b = remainder # Using the remainder as the new divisor for the next iteration
            
    # Returning the last non-zero remainder, which is the GCD, when b becomes zero
    return a

# Just for testing purposes - To be taken out
# print("The GCD/value of a is {}.".format(Euclidean_Alg(67, 89)))


def EEA(a, b):
    """Extended Euclidean Algorithm to find integers s and t such that as + bt = gcd(a, b)"""
    # checking that both inputs are integers
    if not isinstance(a, int) or not isinstance(b, int):
        raise TypeError("Inputs must be integers.")
    
    # Checking that both inputs are positive
    if a <= 0 or b <= 0:
        raise ValueError("Inputs must be positive integers.")
        
    # Initialize coefficients for Bezout's identity
    s1, s2 = 1, 0 # s1 tracks coefficient of "a", s2 tracks coefficient of 'b
    t1, t2 = 0, 1 # t1 and t2 do the same for the other value
        
    # Continue until b becomes 0
    while b != 0:
        q = a // b # computing the quotient
        a, b = b, a % b # updating a and b with new values (remainder step)
        s1, s2 = s2, s1 - q * s2 # updating coefficients s
        t1, t2 = t2, t1 - q * t2 # updating coefficients t
        
    # Returning GCD and the final coefficients (Bezout's identity: a*s1 + b*t1 = GCD)
    return a, (s1, t1)

# Just for testing purposes - To be taken out
# print("The GCD and Bezout's coefficients are {}.".format(EEA(67, 89)))


# This function finds a public key exponent e for RSA encryption.
def Find_Public_Key_e(p, q):
    """Find a public key exponent e for RSA encryption"""
     # This function will run a loop to find e such that e is relatively prime to (p - 1) (q - 1)
    # and not equal to p or q
    
    # validating input primes are greater than 1
    if p <= 1 or q <= 1:
        raise ValueError("Inputs must be primes greater than 1.")
        
    n = p * q # computing the RSA modulus n
    phi = (p - 1) * (q - 1) # computing Euler's totient function phi(n)
    
    # looping through odd integers to find a valid public exponent e
    for e in range(3, phi, 2): # starting at 3 because 1 is too small and insecure and increases by 2 to skip even numbers
        # check if e is coprime with phi(n) and not equal to p or q
        if Euclidean_Alg(e, phi) == 1 and e != p and e != q:
            # if e is valid, return n and e
            return n, e # returning modulus n and public exponent e
        
    # if no valid e is found, raise an error
    raise ValueError("Couldn't find a valid public exponent e.")
    
# Just for testing purposes - To be taken out
#print("RSA modulus n and Public key e are {}.".format(Find_Public_Key_e(360019589, 487342589)))

def Find_Private_Key_d(e, p, q):
    """Find the private key exponent d for RSA decryption"""
    # this function finds the decryption exponent d, such that d is the modular inverse of e
    
    # computing Euler's totient function phi(n)
    phi = (p - 1) * (q - 1)
    #print(f"DEBUG in Find_Private_Key_d: e={e} ({type(e)}), phi={phi} ({type(phi)})") # Debugging output for e and phi types

    # using the extended Euclidean Algorithm to find the inverse of e mod phi(n)
    gcd, (d, _) = EEA(e, phi)
    
    # if e and phi(n) are not coprime, modular inverse does not exist
    if gcd != 1:
        raise ValueError("e and phi(n) must be coprime.")
        
    # checking that d is positive and returning it
    return d % phi

# Just for testing purposes - To be taken out
#print("Private key d is {}.".format(Find_Private_Key_d(3, 360019589, 487342589)))


def Convert_Text(_string):
    """Convert a string to its ASCII representation
    For example, 'hello' becomes [104, 101, 108, 108, 111].
    We may use order() to sort the list of ASCII values if needed."""
    # this function converts each character in the string to its ASCII value
    
    # using list comprehension to convert each character to its ASCII value
    integer_list = []
    for char in _string:
        if not isinstance(char, str) or len(char) != 1: # ensure each character is a single character string
            raise ValueError("Input must be a string of single characters.")
        integer_list.append(ord(char)) # converting character to its ASCII value using ord()
    # returning the list of ASCII values
    return integer_list

# Just for testing purposes - To be taken out
# print("The ASCII values of the string are {}.".format(Convert_Text("Pizza is life!")))

def Convert_Num(_list):
    """Convert a list of integers to a string
    For example, [104, 101, 108, 108, 111] becomes 'hello'."""
    # this function converts each integer in the list to its corresponding character
    
    # using list comprehension to convert each integer to its character
    char_list = []
    for num in _list:
        if not isinstance(num, int): # ensure each item is an integer
            raise ValueError("Input must be a list of integers.")
        char_list.append(chr(num)) # converting integer to character using chr()
    # joining the characters to form a string and returning it
    return ''.join(char_list)
# Just for testing purposes - To be taken out
# print("The string from ASCII values is {}.".format(Convert_Num([80, 105, 122, 122, 97, 32, 105, 115, 32, 108, 105, 102, 101, 33])))


def Encode(n, e, message):
    """Encode a message using RSA encryption"""
    """This function takes a message, converts it to ASCII, and then encrypts it using the public key (n, e)."""

    #validating inputs
    if not isinstance(n, int) or n <= 0: # ensure n is a positive integer
        raise ValueError("n must be a positive integer.")
    if not isinstance(message, str): # ensure message is a string
        raise ValueError("Message must be a string.")
    
    # converting the message to its ASCII representation
    ascii_values = Convert_Text(message) # converting message to ASCII values

    cipher_text = [] # initializing an empty list to store the encrypted values
    # iterating through each ASCII value to encrypt it
    for value in ascii_values:
        if value < 0:
            raise ValueError("ASCII values must be non-negative integers.")
        # encrypting each ASCII value using the formula: c = m^e mod n
        cipher_value = FME(value, e, n)
        cipher_text.append(cipher_value) # appending the encrypted value to the cipher text list
    # returning the list of encrypted values
    return cipher_text

# Just for testing purposes - To be taken out
#print("The encrypted message is {}.".format(Encode(175452878593975921, 3, "My public key is trust. My private key is snacks.")))


def Decode(n, d, cipher_text):
    """Decode a message using RSA decryption"""
    """This function takes an encrypted message (cipher text) and decrypts it using the private key (n, d)."""

    #validating inputs
    if not isinstance(n, int) or n <= 0: # ensure n is a positive integer
        raise ValueError("n must be a positive integer.")
    if not isinstance(cipher_text, list): # ensure cipher_text is a list
        raise ValueError("Cipher text must be a list of integers.")
    
    decrypted_message = [] # initializing an empty list to store the decrypted ASCII values
    # iterating through each encrypted value to decrypt it
    for value in cipher_text:
        if value < 0:
            raise ValueError("Cipher text values must be non-negative integers.")
        # decrypting each value using the formula: m = c^d mod n
        decrypted_value = FME(value, d, n)
        decrypted_message.append(decrypted_value) # appending the decrypted ASCII value to the list

    # converting the decrypted ASCII values back to characters and returning the string
    return Convert_Num(decrypted_message)   

# Just for testing purposes - To be taken out
#print("The decrypted message is '{}'.".format(Decode(175452878593975921, 116968585164409163, [456533, 1771561, 32768, 1404928, 1601613, 941192, 1259712, 1157625, 970299, 32768, 1225043, 1030301, 1771561, 32768, 1157625, 1520875, 32768, 1560896, 1481544, 1601613, 1520875, 1560896, 97336, 32768, 456533, 1771561, 32768, 1404928, 1481544, 1157625, 1643032, 912673, 1560896, 1030301, 32768, 1225043, 1030301, 1771561, 32768, 1157625, 1520875, 32768, 1520875, 1331000, 912673, 970299, 1225043, 1520875, 97336])))
    
#CODE BREAKING

#This function uses basic brute force factorization algorithm to break the encryption in our RSA project
def factorize(n):
    #n is a number, return the smallest factor of n
    for i in range(2, n): # starts at 2 and checks divisibility up to n - 1.
        if n % i == 0:
            return i # Found a factor - i is the smallest factor
    return False # No factor found, return false (n may be prime)


#Trying this out

#n = 175452878593975921  
#p = factorize(n)
#print("The smallest factor of", n, "is:", p)

#if p:
    #q = n // p
    #print(f"Factors of {n} are {p} and {q}")
#else:
    #print("No factor found (n may be prime)")