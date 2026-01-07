""" The phrase "Hello, world" is often the first code written 
by new programmers. In python its a very simple line of 
code: print('hello, world'). To me its kinda become a meme. So, 
I've decided to write some code that is practically in animation which 
prints the phrase 'hello, world', but way more complicated and unecessary. 
"""

import time 
import random


random.seed(None)

def borders():
    """ Adds borders to terminal """

    # Random letters
    letters = ['!', '$', '^', '\\', '-', '#', '?', '/', ']', '|', '>', 'x', 
               ')', '@', '&', '*', '?', 'Q', 'C', 'F', '+', '-', '_', '-']
    
    # String to add to
    string = ''

    # Add 150 letters to border
    for i in range(180):
        

        # Perform operation until '*' letter is selected
        while True:
            # time.sleep(0.000001)
            # remember old string
            old_string = string

            # Shuffle letters and select the first letter
            random.shuffle(letters)
            letter = letters[0]

            # Add letter to string
            string += letter

            # Print to terminal
            print('\r', end='') # Allows you to rewrite line
            print(string, end='', flush=True) # Flush is needed to make sure line is printed b/c there is no newline

            # If letter = * break loop
            if letter == '*':
                break

            # reset string otherwise
            else:
                string = old_string

    print() # Add newline at end 

def line(symbol: str, spots: list, symbol2 = '', spots2 = []):
    """Prints a line to the terminal character by character with the given
    symbols and corresponding places (spots) to print symbols. Creates a 
    shuffling effect as it will shuffle and print symbols to the terminal until
    the correct symbol is found

    Ex:
    input: line(symbol ='|', spots=[1, 3]) 
    Output:
     +  
     |  
     | >
     | |

    Args:
        symbol (str): Symbol to be printed to terminal
        spots (list): Position to print symbol
        symbol2 (str, optional): Second symbol to be printed. Defaults to ''.
        spots2 (list, optional): Position of second symbol. Defaults to [].
    """

    # Create dictionary that will contain symbol and corresponding spots
    d ={}

    # Create list of characters that generator wil randomly select from
    letters = ['!', '$', '^', '\\', '-', '#', '?', '/', ']', '|', '>', 'x', 
               ')', '@', '&', '*', '?', 'Q', 'C', 'F', '+', '-', '_', '-', 'M',
               'J', '"', ']', '{','}', 'R', 'Z', '$', '@', '?', '~', '`', '%', '+'
               , '=', ',']

    # Assign spots to symbols
    for spot in spots:
        d[spot] = symbol
    for spot in spots2:
        d[spot] = symbol2
    

    # Sort symbol dictionary
    symbols = dict(sorted(d.items()))
    string = ''
    
    # each line will only be 180 characters long
    for i in range(180):
        
        # If position is in dictionary
        if i in symbols.keys():
            
            # Search and print output from letters until character is found
            while True:
                time.sleep(0.000005) # To delay
                old_string = string # Remember old string

                # Randomly select 1 character from letters
                random.shuffle(letters) 
                letter = letters[0]

                # add letter to string and print output
                string += letter
                print('\r', end='')
                print(string, end='')
                
                # If its correct letter break loop
                if letter == symbols[i]:
                    break

                # If not reset string
                else:
                    string = old_string

        # If not in dictionary add space instead
        else:
            print('\r', end='')
            string += ' '
            print(string, end='', flush=True)
    print()
    






print("\033[?25l", end="") # Removes cursor

# Generate borders and create some space
borders()
print()
print()
print()

# Write hello world line by line
line('_', [16, 17, 19, 20, 22, 23, 25, 67, 68, 70, 71, 73, 74, 
           76, 105, 106, 108, 109, 111, 112, 114, 121, 122, 124, 125, 127, 128, 130, 153, 154, 156, 157, 159, 160, 162, 163])
line('|', [1, 11, 15, 26, 32, 49, 66, 77, 87, 93, 99, 104, 115, 120, 131, 136, 152, 164])
for i in range(2):
    line('|', [1, 11, 15, 26, 32, 49, 66, 77, 87, 93, 99, 104, 115, 120, 131, 136, 152, 165])
line('|', [1, 11, 15, 26, 32, 49, 66, 77, 87, 93, 99, 104, 115, 120, 131, 125, 136, 152, 166], '_', [2, 3, 5, 6, 8, 9, 17, 18, 20, 21, 23, 24, 121, 122, 124, 125, 127, 128, 130])
line('|', [1, 11, 15, 32, 49, 66, 77, 87, 93, 99, 104, 115, 120, 123, 136, 152, 166], '_', [124])
line('|', [1, 11, 15, 32, 49, 66, 77, 87, 93, 99, 104, 115, 120, 125, 136, 152, 165], '_', [126])
line('|', [1, 11, 15, 32, 49, 66, 77, 87, 93, 99, 104, 115, 120, 127, 136, 152, 165], '_', [128])
line('|', [1, 11, 15, 32, 49, 66, 77, 87, 93, 99, 104, 115, 120, 129, 136, 152, 164], '_', [17, 18, 20, 21, 23, 24, 26, 34, 35, 37, 38, 40, 41, 43, 44, 51, 52, 
                                                         54, 55, 57, 58, 60, 61, 67, 68, 70, 71, 73, 74, 76, 88, 89, 91, 92, 94, 
                                                         95, 97, 98, 105, 106, 108, 109, 111, 112, 114, 130, 138, 139, 141, 142, 144, 145, 147, 
                                                         148, 153, 154, 156, 157, 159, 160, 162, 163])
line(',', [79])


# Create borders and space 
print()
print()
print()
borders()

print("\033[?25h", end="") # Puts cursor back





