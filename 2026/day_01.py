from pathlib import Path
from collections import Counter
import math


def get_input():
    '''Parse the input text file in the current directory and return lines as a list.

    Returns:
        list: List populated with each line from the input file as a separate element.
    '''
    return [line for line in Path(__file__).parent.joinpath('input.txt').read_text().split('\n')]


def do_it():
    '''Run both part 1 and 2 in the same call. 
    
    For part 1 - Find the three most common numbers in the list and multiply them.
    For part 2 - Find the three least common numbers in the list and multiply them.

    Returns:
        int, int: Product of the three most common numbers (part 1 answer), Product of the three least common numbers (part 2 answer)
    '''
    numbers_list = list(map(int, get_input())) # Grab the numbers as a list of int() 
    three_most_common = [number[0] for number in Counter(numbers_list).most_common(3)] # Get the 3 most common numbers
    three_least_common = [number[0] for number in Counter(numbers_list).most_common()[-3:]] # Get the 3 least common numbers
    
    return math.prod(three_most_common), math.prod(three_least_common)

if __name__ == '__main__':
    part_one, part_two = do_it()
    print("Part 1:", part_one) # Product of the 3 most common numbers
    print("Part 2:", part_two) # Product of the 3 least common numbers
