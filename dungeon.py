"""
Group Members: # TODO - Eric Zhao, Eric Lee, Dennis Chan
"""

# DO NOT CHANGE OR REMOVE THE FOLLOWING LINES
import random
import utilities
# DO NOT CHANGE OR REMOVE THE PRECEDING LINES


# CONSTANTS --- DO NOT CHANGE THESE VALUES ANYWHERE
MAP_SQUARE_CHASM: str = 'O'
MAP_SQUARE_EMPTY: str = ' '
MAP_SQUARE_HEALTH: str = '+'
MAP_SQUARE_KEY: str = 'k'
MAP_SQUARE_LOCK: str = '@'
MAP_SQUARE_PEBBLE: str = '.'
MAP_SQUARE_PEBBLES: str = ':'
MAP_SQUARE_PLANK: str = '='
MAP_SQUARE_PLANK_SET: str = 'I'
MAP_SQUARE_ROCK: str = '#'
MAP_SQUARE_ROPE: str = '&'
MAP_SQUARE_ROPE_TIED: str = '~'
MAP_SQUARE_SLINGSHOT: str = 'Y'


# MEMBER VARIABLES --- DO NOT CHANGE INITIAL VALUES, BUT YOU CAN ASSIGN NEW VALUES ELSEWHERE IN CODE
width: int = -1
height: int = -1
dungeon_map: list[list[str]] = []  # NOTE: Each square in the map is a one-character string. Each row is a list of squares. The map is a list of rows.


def get_map_square(x: int, y: int) -> str:
    """
    Returns the map square at the location (x, y).
    The value returned for invalid coordinates is a rock.
    :param x: int, horizontal index in the map
    :param y: int, vertical index in the map
    :return: str, single character
    """
    global width, height, dungeon_map  # DO NOT REMOVE --- ALLOWS YOU TO ACCESS MEMBER VARIABLES DEFINED ABOVE
    result = MAP_SQUARE_ROCK
    if 0 <= x and x < width and\
        0 <= y and y < height:
        result = dungeon_map[y][x]
        pass
    return result


def set_map_square(x: int, y: int, current_value: str, new_value: str) -> bool:
    """
    Updates the square at location (x, y) with a new value.
    Validates that the caller has first checked the current value
    by comparing the parameter current_value the actual current value.
    Only if the values of x, y, and current_value are valid does the udpate happen.
    :param x: int, horizontal index in the map
    :param y: int, vertical index in the map
    :param current_value: str, single character
    :param new_value: str, single character
    :return: True if update happened, False if update did not happen
    """
    global width, height, dungeon_map  # DO NOT REMOVE --- ALLOWS YOU TO ACCESS MEMBER VARIABLES DEFINED ABOVE
    result = False
    if 0 <= x and x < width and\
        0 <= y and y < height and\
        current_value == dungeon_map[y][x]:
        dungeon_map[y][x] = new_value
        result = True
    return result


def clear_map_square(x: int, y: int, current_value: str) -> bool:
    """
    Uses the set_map_square() function to set the square to empty.
    :param x: int, horizontal index in the map
    :param y: int, vertical index in the map
    :param current_value: str, single character
    :return: True if update happened, False if update did not happen
    """
    return set_map_square(x, y, current_value, MAP_SQUARE_EMPTY)


def draw_map_row(center_x: int, center_y: int, row_offset: int, screen_radius: int, player_symbol: str, werewolf) -> str:
    """
    Returns a string to display for what the map should look like on this row of the screen.
    :param center_x: int, horizontal index in the map that should be at the center of the screen
    :param center_y: int, vertical index in the map that should be at the center of the screen
    :param row_offset: int, which row of the screen is being displayed (top row is 0)
    :param screen_radius: int, how many characters to show between the center of the map and the edge of the map
    :param player_symbol: str, one character representing the player
    :param werewolf: werewolf module
    :return: str, a portion of the map to display
    """
    result = ""  # The result is a string that we are building one character at a time, going from left to right across the screen in a single row.
    row = center_y - screen_radius + row_offset  # USE VALUE OF THIS VARIABLE row
    for column in range(center_x - screen_radius, center_x + screen_radius + 1):
        if row == center_y and column == center_x:
            result += player_symbol
        elif row == werewolf.y and column == werewolf.x:
            result += werewolf.get_symbol()
        else:
            result += get_map_square(column, row)
        pass
    return result


def load_game(filename: str) -> tuple:
    """
    Loads a file with the given filename.
    :param filename: str, name of file to load
    :return: tuple of player and werewolf data if file is valid, or False if file is invalid
    """
    global width, height, dungeon_map  # DO NOT REMOVE --- ALLOWS YOU TO ACCESS MEMBER VARIABLES DEFINED ABOVE

    try:
        with open(filename, 'r') as file_handler:
            file_text = file_handler.read()
    except FileNotFoundError as error:
        return False

    lines = file_text.split('\n')
    line = lines.pop(0)

    var_text = line.split(' ')
    temp_width, temp_height, player_x, player_y, player_symbol, werewolf_x, werewolf_y, werewolf_health, werewolf_stun_count =\
        int(var_text[0]), int(var_text[1]), int(var_text[2]), int(var_text[3]), var_text[4], int(var_text[5]), int(var_text[6]), int(var_text[7]), int(var_text[8])

    temp_dungeon_map = []  # Store the dungeon map from the file in a temporary variable before we decide to throw out our old map.
    while len(temp_dungeon_map) < temp_height and len(lines) > 0:
        row = lines.pop(0)
        if row != '':
            temp_dungeon_map.append(list(row))  # What does list do here?
    squares = 0
    for row in temp_dungeon_map:  # Count up the number of squares in the file's map.
        squares += len(row)
    if squares != temp_width * temp_height:
        # Validation: If the number of squares in the dungeon map does not match the width and height values in the file, that is a problem.
        return False

    # The data from the file is valid so now we can update the real width, height, and dungeon_map variables.
    width = temp_width
    height = temp_height
    dungeon_map = temp_dungeon_map

    player_inventory = {}  # USE THIS DICTIONARY FOR NEXT TASK
    for line in lines:
        values = line.split(' ')
        player_inventory[values[0]] = int(values[1])

    return (
        player_x,
        player_y,
        player_symbol,
        player_inventory,
        werewolf_x,
        werewolf_y,
        werewolf_health,
        werewolf_stun_count
    )


def load_default_game() -> tuple:
    """
    Loads the default game.
    :return: tuple of player and werewolf data
    """
    global width, height, dungeon_map  # DO NOT REMOVE --- ALLOWS YOU TO ACCESS MEMBER VARIABLES DEFINED ABOVE
    width = 5
    height = 3
    dungeon_map = [list("&.@:="), list("     "), list("OYO k")]
    return (
        2,    # player x
        1,    # player y
        '>',  # player symbol
        {'+': 1}, # inventory
        0,    # werewolf x
        1,    # werewolf y
        1,    # werewolf health
        0,    # werewolf stun count
    )


def save_game(filename: str, player_x: int, player_y: int, player_symbol: str, inventory: dict, werewolf) -> bool:
    """
    Saves game data to a file with the given filename.
    :param filename: str, name of file to save
    :param player_x: int, player's x coordinate (horizontal index in the map)
    :param player_y: int, player's y coordinate (vertical index in the map)
    :param player_symbol: str, one character representing the direction the player is looking
    :param inventory: dict, player's inventory
    :param werewolf: werewolf module
    :return: True if game was saved successfully, False if game was not saved successfully
    """
    global width, height, dungeon_map  # DO NOT REMOVE --- ALLOWS YOU TO ACCESS MEMBER VARIABLES DEFINED ABOVE
    try:
        with open(filename, 'w') as file_handler:
            file_handler.write(f'{width} {height} {player_x} {player_y} {player_symbol} {werewolf.x} {werewolf.y} {werewolf.health} {werewolf.stunned_count}')
            for row in dungeon_map:
                file_handler.write("\n")
                for symbol in row:
                    file_handler.write(symbol)
            for item, count in inventory.items():
                file_handler.write(f'\n{item} {count}')
            pass
    except:
        return False
    return True


def get_random_empty_location(player_x: int, player_y: int, min_distance_from_player: int) -> tuple:
    """
    Returns a random empty location in the dungeon that is at least min_distance_from_player from the location (player_x, player_y).
    :param player_x: int, player's x coordinate (horizontal index in the map)
    :param player_y: int, player's y coordinate (vertical index in the map)
    :param min_distance_from_player: int, minimum distance from player that makes an empty square eligible to be chosen
    :return: tuple of (x, y) if a valid empty location is found, or None if no valid locations can be found
    """
    global width, height, dungeon_map  # DO NOT REMOVE --- ALLOWS YOU TO ACCESS MEMBER VARIABLES DEFINED ABOVE
    empty_locations = []  # USE THIS LIST FOR NEXT TASKS
    for row in range(height):
        for column in range(width):
            if get_map_square(column, row) == MAP_SQUARE_EMPTY and\
                utilities.manhattan_distance(player_x, player_y, column, row) >= min_distance_from_player:
                empty_locations.append((column, row))
    size = len(empty_locations)
    if size == 0:
        return None
    return empty_locations[random.randrange(size)]


def are_these_two_locations_visible_to_each_other(first_x: int, first_y: int, second_x: int, second_y: int, can_see_past_function) -> bool:
    """
    Answers the question of whether someone at location (first_x, first_y) could see someone or something at location (second_x, second_y).
    There are different rules for who can see past what, so the caller provides a can_see_past_function to help us decide.
    :param first_x: int, horizontal index in the map
    :param first_y: int, vertical index in the map
    :param second_x: int, horizontal index in the map
    :param second_y: int, vertical index in the map
    :param can_see_past_function: function, returns True/False for whether the viewer can see past the square at location (x, y)
    :return: True if can see from (first_x, first_y) to (second_x, second_y), or False if cannot
    """
    are_visible = True
    if first_x == second_x:
        direction = utilities.sign(second_y - first_y)
        for i in range(first_y + direction, second_y, direction):
            if not can_see_past_function(first_x, i):
                are_visible = False
                break
    elif first_y == second_y:
        direction = utilities.sign(second_x - first_x)
        for i in range(first_x + direction, second_x, direction):
            if not can_see_past_function(i, first_y):
                are_visible = False
                break
    else:
        are_visible = False
    return are_visible
