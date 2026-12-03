from pathlib import Path
import numpy as np


def get_input():
    '''Parse the input text file in the current directory and return lines as a list.

    Returns:
        list: List populated with each line from the input file as a separate element.
    '''
    return [line for line in Path(__file__).parent.joinpath('input_2.txt').read_text().split('\n')]


def do_it():
    '''Run both part 1 and 2 in the same call. 
    
    For part 1 - Find the distance traveled based on the input as it is.
    For part 2 - Find the distance traveled based on the resorted input.

    Returns:
        int, int
    '''
    input = get_input()
    tree_rows = dict()

    for idx, line in enumerate(input):
        tree_positions = [i for i, char in enumerate(line) if char == "#"]
        tree_rows[idx] = tree_positions

    square_counter = 0
    for row_number, tree_positions in tree_rows.items():
        for idx, tree_location in enumerate(tree_positions):
            if idx < len(tree_positions) - 1:
                for further_position in range(idx+1, len(tree_positions)):
                    distance_to_next_tree = tree_positions[further_position] - tree_location
                    if (row_number + distance_to_next_tree) < len(tree_rows):
                        square_possible_row = tree_rows[row_number+distance_to_next_tree]
                        if tree_location in square_possible_row and tree_positions[further_position] in square_possible_row:
                            square_counter += 1

    return square_counter, square_counter


if __name__ == '__main__':
    part_one, part_two = do_it()
    print("Part 1:", part_one) #
    print("Part 2:", part_two) #
