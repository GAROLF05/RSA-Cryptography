''' 
Nameer Hanif 2231497
MAT-LCT Topics in Advanced Mathematics
H. Mariah, instructor
Project, RSA
'''
 
import math
import random
 
# PART I
def check_prime(n:int):
    ''' 
    This function uses trial division to check if the number n is
    prime. If n is prime, return True. If n is not prime, return False.
    '''
    
    if n<=1:
        return False
    
    for i in range(2,math.isqrt(n)+1):
        '''
        This for loop is used to iterate through any numbers between 2 and 
        the largest integer that is smaller than the sqrt(n), and check if
        the number n is divisible by any of those numbers.
        '''
        
        if n%i == 0:
            return False
        
    return True
        
def two_primes(a:int):
    '''This function randomly selects distinct primes of size about 2^a'''
    
    x = 2**(a-1)
    y = 2**a
    p = q = 0
 
    while True:
        '''
        This while loop is used to keep generating random numbers p and q,
        between x and y, and it will stop running until they are both primes 
        and not equal to one another
        '''
        
        p = random.randint(x,y)
        q = random.randint(x,y)
 
        if check_prime(p) and check_prime(q) and p!= q:
            return p,q
        else:
            continue
    
 
def generate_key(p:int, q:int):
    '''
    This key generating function takes two primes p and q and returns a tuple of
    two tuples. The first tuple is the public key (m,k) and the second tuple is
    the private key (p,q,e)
    '''
    
    m = p * q
    phi_m = (p-1)*(q-1) 
 
    k = random.randint(2,phi_m)
    while math.gcd(k,phi_m) != 1:
        '''
        This while loop is used to keep generating a random integer k between 2 and phi(m),
        and it will stop running only when k and phi(m) are relatively prime to eachother 
        (their gcd = 1).
        '''
        
        k = random.randint(2,phi_m)
    
    e = pow(k,-1,phi_m)
    
    return ((m,k),(p,q,e))
 
 
def encrypt(public_key: tuple[int,int], message: int):
    '''
    This function encrypts a message using the given public key. The message
    input into this message should be one block from a possibly longer message.
    '''
    
    m,k = public_key
    encrypted_message = pow(message, k, m)
 
    return encrypted_message
 
def decrypt(private_key: tuple[int,int,int], encrypted_message: int):
    '''
    This function decrypts an encrypted message using the given private key. The
    message input into this encrypted message should be one block from a possibly 
    longer encrypted message.
    '''
 
    p,q,e = private_key
    m = p * q
    decrypted_message = pow(encrypted_message, e, m)
 
    return decrypted_message
 
 
# PART 2
def text_to_utf8_string(message: str) -> str:
    '''
    This function converts a string message to a UTF8 string integer_message.
    It will return the message in the form of a string integer message
    '''
    
    integer_message = ''
 
    for letter in message:
        '''
        The for loop is used to iterate through every letters of the string
        message, convert it to UTF8, add 100 to it, and update the integer 
        message through concatenation, until the last letter.
        '''
        
        integer_message += str(ord(letter)+100)
 
    return integer_message
 
 
def message_blocks(numeric_message:str, block_length:int) -> list:
    '''
    This function will take the string numeric_message and seperate it
    into blocks of integers according to the block length. It will return
    a list, where its elements are the blocks of integers from the numeric_message.
    '''
    
    blocks = []
    for i in range(0,len(numeric_message),block_length):
        '''
        The for loop is used to append each block of integers into a list blocks containing
        all blocks of integers from numeric_message.
        '''
        
        blocks.append(int(numeric_message[i:i+block_length]))
    
    return blocks
 
 
def encrypt_list(message_list:list, public_key: tuple[int,int]) -> list[int]:
    '''
    This function should encrypt each integer in a list using the provided public key
    '''
    
    encrypted_list = []
    for val in message_list:
        '''
        The for loop is used to encrypt each integer blocks from the message_list, by using
        the encrypt function and appending each value it returns into the empty encrypted_list,
        until the last element of this list.
        '''
        
        encrypted_list.append(encrypt(public_key,val))
 
    return encrypted_list
 
 
def encrypt_text_to_integer_blocks(public_key: tuple[int,int],message: str, block_length:int):
    '''
    This function converts a typed message into a list of encrypted blocks. If someone wants
    to send Alice a secret message, this function returns what they should send
    '''
 
    encrypted_message_blocks = encrypt_list(message_blocks(text_to_utf8_string(message),block_length),public_key)
 
    return encrypted_message_blocks
 
 
def decrypt_list(encrypted_message_list:list[int], private_key: tuple[int,int,int]):
    '''
    This function should decrypt each integer in a list encrypted_message_list using
    the provided private key. It returns a list decrypted_list containing decrypted
    integers.
    '''
    
    decrypted_list = []
    for val in encrypted_message_list:
        '''
        The for loop is used to decrypt each integer blocks from the encrypted_message_list, 
        by using the decrypt function, and appending each value it returns into the empty
        decrypted list, until the last element of the encrypted_message_list.
        '''
        
        decrypted_list.append(decrypt(private_key,val))
    return decrypted_list
 
 
def decrypted_message_to_decrypted_string(decrypted_message_list: list[int], block_length: int):
    '''
    This function replaces each block of the decrypted message by the original string that
    created the block.
    Every block except the last block must have length block_length.
    If the block started with a zero (or two zeros), we must pad the block to full length.
    The last block must have a length which makes the total message divisible by 3.
    Since we added 100 at the beginning, the last block may need to be padded with a zero.
    '''
    
    total_length = 0
    decrypted_message_string = []
    for x in decrypted_message_list[:-1]:
        '''
        The for loop will iterate through every block of integers in the list decrypted_message_list
        (except the last one), convert it into a string and append it in the list decrypted_message_string 
        containing string elements. If some blocks are shorter than the block length, it will fill it with 0 
        until it is of block length, and then append it in the list decrypted_message_string.
        '''
        
        if len((str(x))) < block_length:
            decrypted_message_string.append(str(x).zfill(block_length))
            
        else:    
            decrypted_message_string.append(str(x))
            
    for l in decrypted_message_string:
        '''
        This for loop is used to add the length of each element in the list decrypted_message_string
        to a variable total_length, in order to get the total length of the message, excluding the 
        last element.
        '''
        
        total_length += len(l)
    
    length_str = total_length + len(str(decrypted_message_list[-1]))
 
    if (length_str)%3 == 0:
        decrypted_message_string.append(str(decrypted_message_list[-1]))
    
    elif (length_str)%3 == 1:
        decrypted_message_string.append(str(decrypted_message_list[-1]).zfill(2+len(str(decrypted_message_list[-1]))))
 
    elif (length_str)%3 == 2:
        decrypted_message_string.append(str(decrypted_message_list[-1]).zfill(1+len(str(decrypted_message_list[-1]))))
    
 
    return decrypted_message_string
 
def decrypted_string(decrypted_list:list):
    '''
    This function takes the list decrypted_list and returns a string decrypted 
    composed of every elements from the list joined with eachother.
    '''
    
    decrypted = ''
 
    return decrypted.join(decrypted_list)
 
def string_to_text(decrypted:str):
    '''
    The function will convert the decrypted string containing numeric decrypted strings
    into a message string by going through UTF8 conversion.
    '''
    
    message = ''
    for i in range(0,len(decrypted),3):
        message += chr(int(decrypted[i:i+3])-100)
    
    return message
 
 
def decrypt_integer_blocks_to_text(private_key: tuple[int,int,int], encrypted_message: list[int], block_length: int):
    '''
    This function takes a list of encrypted integers, decrypts them, and then converts them
    to text using UTF-8. This is what Alice will see once she decrypts Bob's message.
    '''
    
    bobs_message = string_to_text(decrypted_string(decrypted_message_to_decrypted_string(decrypt_list(encrypted_message, private_key),block_length)))
    return bobs_message
 
 
def option1():
    '''
    This is a function that contains all necessary tasks for option 1 from the original menu.
    '''
    while True:
        '''
        This while loop is used to constantly ask the user to input a public key until all the
        conditions are met. Once they are met, it breaks from the loop and moves on to the next
        part.
        '''
        
        public_key = input("\nPlease enter your public key seperated by a comma as such (m, k): ")
        public_key_l = public_key.split(', ')
                
        
        if len(public_key_l)!=2:
            print('\nYour public key must have only 2 values! Please try again and enter a valid public key...')
            continue
        m, k = public_key_l
        
        if not m.isdigit() or not k.isdigit():
            print('\nBoth values of the public key must be integers! Please try again and enter a valid public key...')
            continue
        
        m, k = int(m), int(k)
 
        break
    
    while True:
        '''
        This while loop is used to constantly ask the user to input a message using the same public key,
        until they ask to go back to the original RSA portal menu. Once the user decides to go back to the 
        menu, the function will return.
        '''
        
        message = input('\nEnter the message you want to encrypt: ')
        
        while True:
            '''
            This while loop is used to constantly ask the user to input a valid block length, until the condition is met.
            Once the condition is met, it breaks the loop and moves on to the next part.
            '''
            
            block_length_str = input('\nEnter the block length for the integer messages: ')
 
            if not block_length_str.isdigit():
                print('\nBlock length must be of type integer! Please try again and enter a valid block length...')
                continue
 
            if int(block_length_str) >= len(str(m)):
                print('\nYour block length should be less than the length of the first value of your public key (m)...')
                continue
 
            if (3*len(message)) % int(block_length_str) != 0:
                print(f'\nYour block length should be a divisor of {3*len(message)}')
                continue
 
            else:
                block_length=int(block_length_str)
                break
 
        encrypted = encrypt_text_to_integer_blocks((m,k),message,block_length)
        print('\nHere is your encrypted message: ', encrypted)
 
        while True:
            '''
            This while loop is used to constantly ask the user if they would like continue the encryption
            using the same public key. If they answer yes, it will break and go back to the loop that constantly
            asks the user to input their message; if they answer no, the function will return and go back to the 
            RSA portal menu.
            '''
            
            encryption_continue = input('\nWould you like to encrypt another message using the same public keys? (y/n): ')
 
            if encryption_continue.lower() == 'y':
                break
            elif encryption_continue.lower() == 'n':
                return
            else:
                print('\nPlease choose a valid option between "y" or "n"...')
                continue
 
 
        
def option2():
    '''
    This is a function that contains all necessary tasks for option 2 from the original menu.
    '''
    
    while True:
        '''
        This while loop is used to constantly ask the user to input a private key until all the
        conditions are met. Once they are met, it breaks from the loop and moves on to the next
        part.
        '''
        
        private_key = input('\nPlease enter the private key seperated by a comma as such (p, q, e): ')
        private_key_l = private_key.split(', ')
        
 
        if len(private_key_l)!= 3:
            print('\nYour private key must have exactly 3 values! Please try again and enter a valid private key...')
            continue
        
        p,q,e = private_key_l
        
        if not (private_key_l[0].isdigit() and private_key_l[1].isdigit() and private_key_l[2].isdigit()): 
            print('\nAll 3 values of your private key must be integers! Please try again and enter a valid private key...') 
            continue 
 
        p,q,e = int(p), int(q), int(e)
 
        if not (check_prime(p) and check_prime(q)):
            print('\nThe first two values of your private key must be prime! Please try a different private key...')
            continue
 
        break
 
    while True:
        '''
        This while loop is used to constantly ask the user to input a valid set of integer blocks message to decrypt,
        until they ask to go back to the original RSA portal menu. Once the user decides to go back to the menu, the 
        function will return.
        '''
        
        message = input('\nPlease enter the set of integer blocks you are trying to decrypt, seperated by commas as such (000000, 000000, 000000,...): ')
        message_l = message.split(', ')
        msg_l = []
        for i in message_l:
            '''
            This for loop is used to iterate through every integer block in message_l, to ensure that all elements of that list
            are digits and do not include letters. If it does, it breaks this for loop and goes back to the previous while loop,
            asking the user to input a set of integer blocks.
            '''
            
            if not i.isdigit():
               print('\n',i,': this block of integer you have tried to enter is not valid. Please ensure that it only contains numbers! Please try again...')
               break
           
        for x in message_l:
            '''
            This for loop is used to iterate through every element in message_l and append it
            as an integer in a new empty list msg_l.
            '''
            
            msg_l.append(int(x))
            
        while True:
            '''
            This while loop is used to constantly ask the user to input a valid block length, until the condition is met.
            Once the condition is met, it breaks the loop and moves on to the next part.
            '''
            
            block_length_str = input('\nEnter the block length for the integer messages: ')
 
            if not block_length_str.isdigit():
                print('\nBlock length must be of type integer! Please try again and enter a valid block length...')
                continue
            
            else:
                block_len=int(block_length_str)
                break
        
        decrypted = decrypt_integer_blocks_to_text((p,q,e),msg_l,block_len)
        print('\nHere is your decrypted message: ', decrypted)
 
        while True:
            '''
            This while loop is used to constantly ask the user if they would like continue the decryption
            using the same private key. If they answer yes, it will break and go back to the loop that constantly
            asks the user to input their set of integer blocks; if they answer no, the function will return and go 
            back to the RSA portal menu.
            '''
            
            decryption_continue = input('\nWould you like to decrypt another message using the same private keys? (y/n): ')
 
            if decryption_continue.lower() == 'y':
                break
            elif decryption_continue.lower() == 'n':
                return
            else:
                print('\nPlease choose a valid option between "y" or "n"...')
                continue
 
 
def option3_1():
    '''
    This is a function that contains all necessary tasks for option 3, task 1 from the original menu.
    It generates a public and private key based on the inputs of the user and checks if the conditions
    are met.
    '''
    
    while True:
        '''
        This while loop is used to constantly ask the user to input two valid prime numbers until the
        conditions are met. Once they are met, it breaks from the loop and moves on to the next part.
        ''' 
        
        print('\nYou have decided to provide the system two prime numbers of your choice!')
        two_pr = input('\nPlease provide me with two prime numbers seperated by commas as such (p, q): ')
        two_pr_l = two_pr.split(', ')
 
        if len(two_pr_l)!= 2:
            print('\nYou must input two primes! Please try again...')
            continue
 
        if not (two_pr_l[0].isdigit() and two_pr_l[1].isdigit()):
            print('\nBoth values entered must be integers! Please try again...')
            continue
 
        p1 = int(two_pr_l[0]) 
        q1 = int(two_pr_l[1])
 
        if not (check_prime(p1) and check_prime(q1)):
            print('\nThe two values you entered are not prime! Please try again...')
            continue
 
        break
 
    pub_key, priv_key = generate_key(p1,q1)
 
    print(f'''
You have successfully created your private and public keys!
    - Public key: {pub_key}
    - Private key: {priv_key}
''')
    
def option3_2():
    '''
    This is a function that contains all necessary tasks for option 3, task 2 from the original menu.
    The computer generates a public and private key for the user using the two_primes(a) function.
    '''
    print('\nYou have decided to let the system provide you with two random prime numbers!')
    a = random.randint(10,15) # Here we generate a value between 2 and 15 since we focus only on generating primes up to 2^15
    
    p,q = two_primes(a)
    pub_key, priv_key = generate_key(p,q)
 
    print(f'''
You have successfully created your private key and public keys!
    - Public key: {pub_key}
    - Private key: {priv_key}
''')
 
 
def main():
    '''
    This function acts as a menu to access the option functions. The user inputs an integer 'option' (1,2,3), and 
    it will run the appropriate option function based on their input, and print the appropriate messages. Option 4
    will leave the menu by breaking from the while True loop.
    '''
    while True:
        '''
        This while loop is used to run the menu, until the user chooses the option
        to exit out, then it will break and stop the while loop.
        '''
        menu = '''
Welcome to the RSA Encryption/Decryption Portal! Here are your options:
    1. Encrypt a message with a known public key.
    2. Decrypt a message with a known private key.
    3. Set up RSA (generate keys or provide your own primes!)
    4. Quit the portal.
    '''
        print(menu)
        option = int(input("Select your option: "))
 
        if option == 1:
            option1()
        
        elif option == 2:
            option2()
 
        elif option == 3:
            option3_menu = '''
Welcome to the RSA setup page! Please select one of these options to set up your public and private key:
    1. Provide the system two primes of your choice
    2. Let the system provide you with two primes.
    '''
            print(option3_menu)
            choice = int(input('Select your option: '))
            if choice == 1:
                option3_1()
            elif choice == 2:
                option3_2()
            else:
                print('\nPlease choose a valid option (1 or 2)!')
                continue
        
        elif option == 4:
            print('\nLeaving the RSA portal...')
            break
        
        else:
            print('\nPlease choose a valid option (1, 2, 3, or 4)')
        
# For autograder
if __name__ == "__main__":
    main()
 
    