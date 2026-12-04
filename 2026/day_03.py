from pathlib import Path


def get_input():
    '''Parse the input text file in the current directory and return lines as a list.

    Returns:
        list: List populated with each line from the input file as a separate element.
    '''
    return [line for line in Path(__file__).parent.joinpath('input.txt').read_text().split('\n')]


def do_it():
    '''Run both part 1 and 2 in the same call. 
    
    For part 1 - Find the number of normally oriented squares from the input.
    For part 2 - Find the number of both normally oriented and rotated squares from the input.

    Returns:
        int, int
    '''
    input = get_input()

    # Store where all the # are found in each row inside of a dict
    tree_rows = dict()
    for idx, line in enumerate(input):
        tree_locations = [i for i, char in enumerate(line) if char == "#"]
        tree_rows[idx] = tree_locations

    square_counter_part_one = 0
    for row_number, tree_locations in tree_rows.items(): # Iterate through the dict, starting with the first row down to the last
        for idx, tree_location in enumerate(tree_locations): # Start with every # in every row
            for further_location in range(idx+1, len(tree_locations)): # Taking the current # location, check every # following in the row
                # Take the distance between #s/trees and check the row that's an equal distance lower for two matching #s
                distance_to_next_tree = tree_locations[further_location] - tree_location
                row_to_check_idx = row_number + distance_to_next_tree
                if (row_to_check_idx) < len(tree_rows):
                    row_to_check = tree_rows[row_to_check_idx]
                    # If two matching #s are found count the square
                    if tree_location in row_to_check and tree_locations[further_location] in row_to_check:
                        square_counter_part_one += 1

    return square_counter_part_one, None


if __name__ == '__main__':
    part_one, part_two = do_it()
    print("Part 1:", part_one) #
    print("Part 2:", part_two) #
