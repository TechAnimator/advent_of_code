from pathlib import Path


def get_input():
    '''Parse the input text file in the current directory and return as a string.

    Returns:
        str: Single string of colors from the input file.
    '''
    return Path(__file__).parent.joinpath('input.txt').read_text()


def reorder_colors(start_color, colors):
    ''' Takes in a single color/letter and some configuration of "roygbv" in a set order and reorders the "list" of colors/letters in "roygbv".
    This reordering allows for repeating "roygbv" infinitely since the input can be of variable length.

    Args:
        start_color (str): Meant to be a single letter used as the anchor to handle the reorder.
        colors (str): The string of multiple letters to reorder. For this purpose they'll be some order of "roygbv."

    Returns:
        str: Reordered colors in a single string.
    '''
    # Get the index of the next letter in the "list" of "colors" to start with. Explicitly start at 0 if the index goes past the number of letters.
    start_index = colors.index(start_color) + 1
    if start_index >= len(colors):
        start_index = 0
    
    return colors[start_index:] + colors[:start_index]


def parse_program(program, waypoints):
    ''' Takes in a "program" (the input of letters) to use and processes the entire string through the waypoints.

    Args:
        program (str): A random configuration using the letters in "roygbv" with various amounts of each letter.
        waypoints (str): The letters to feed the program to. For this purpose they are considered "roygbv" in exactly this order.

    Returns:
        int: The "distance" counted using the program and waypoints.
    '''
    counter = 0
    
    for letter in program: # Loop through the entire input.
        for waypoint in waypoints: # Loop through the waypoints until the input matches.
            counter += 1
            if letter is waypoint:
                waypoints = reorder_colors(waypoint, waypoints) # Reorder the waypoint letters so that the current input letter is last.
                break

    return counter


def do_it():
    '''Run both part 1 and 2 in the same call. 
    
    For part 1 - Find the distance traveled based on the input as it is.
    For part 2 - Find the distance traveled based on the resorted input.

    Returns:
        int, int
    '''
    input = get_input()
    waypoints = 'oygbvr' # Start counting at "o" since "r" is just the initial position, but we assume "roygbv" here.
    sorted_input = sorted(input, key=waypoints[::-1].index) # Sort the input based on the reverse order of colors/letters.

    part_one = parse_program(input, waypoints)
    part_two = parse_program(sorted_input, waypoints)
    
    return part_one, part_two


if __name__ == '__main__':
    part_one, part_two = do_it()
    print("Part 1:", part_one) # 
    print("Part 2:", part_two) # 
