from pathlib import Path


def get_input():
    '''Parse the input text file in the current directory and return lines as a list.

    Returns:
        list: List populated with each line from the input file as a separate element.
    '''
    return [line for line in Path(__file__).parent.joinpath('input.txt').read_text().split('\n')]


def do_it():
    '''Run both part 1 and 2 in the same call.
    
    Before sorting through data, it is stored in a dict and the program only searches using values with valid #/tree locations.
    
    For part 1 - Find the number of normally oriented squares from the input.
    For part 2 - Find the number of both normally oriented and rotated squares from the input.

    Returns:
        int, int: Number of normally oriented squares (Part One), Number of normally oriented squares + number of rotated squares (Part Two)
    '''
    input = get_input()

    # Store where all the # are found in each row inside of a dict
    # Example (Key is row number, Value is a list of found "trees") - Key: 1, Value: [31, 45, 76, 78, 96, 100, 114, 116, 126, 138]
    tree_rows = dict()
    for idx, line in enumerate(input):
        tree_locations = [i for i, char in enumerate(line) if char == "#"]
        tree_rows[idx] = tree_locations

    # Iterate through all rows
    square_counter_part_one = 0
    square_counter_part_two = 0
    for point_one_row_num, tree_locations_in_row in tree_rows.items(): # Iterate through the dict, starting with the first row down to the last
        for idx, tree_location in enumerate(tree_locations_in_row): # Start with every # in every row
            for further_location in range(idx+1, len(tree_locations_in_row)): # Taking the current # location, check every # following in the row
                # Take the distance between #s/trees and check the row that's an equal distance lower for two matching #s
                distance_to_next_tree = tree_locations_in_row[further_location] - tree_location
                row_to_check_idx = point_one_row_num + distance_to_next_tree
                if (row_to_check_idx) < len(tree_rows):
                    row_to_check = tree_rows[row_to_check_idx]
                    # If two matching #s are found count the square
                    if tree_location in row_to_check and tree_locations_in_row[further_location] in row_to_check:
                        square_counter_part_one += 1

            # For part 2, finding rotated squares
            # Iterate through every row following the current row and cross check each pair of trees to check for a 3rd
            for point_two_row in range(point_one_row_num + 1, len(tree_rows)):
                # Filter out any trees with the same or earlier location as the first point/tree
                point_two_locations = [loc for loc in tree_rows[point_two_row] if loc > tree_location]
                for point_two_location in point_two_locations:
                    # Point/Tree 3 check based of the row and location difference between points 1 and 2
                    point_three_location = point_two_location - (point_two_row - point_one_row_num)
                    point_three_row = (point_two_location - tree_location) + point_two_row
                    if point_three_row < len(tree_rows) and point_three_location in tree_rows[point_three_row]: # Check for point 4 if point 3 exists
                        # Point 4 check based of the row and location difference between points 2 and 3
                        point_four_location = point_three_location - (point_three_row - point_two_row)
                        point_four_row = point_three_row - (point_two_location - point_three_location)
                        if point_four_location in tree_rows[point_four_row]: # If point 4 exists add the valid square to the count
                            square_counter_part_two += 1

    square_counter_part_two = square_counter_part_two + square_counter_part_one

    return square_counter_part_one, square_counter_part_two


if __name__ == '__main__':
    part_one, part_two = do_it()
    print("Part 1:", part_one) #
    print("Part 2:", part_two) #