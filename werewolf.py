"""
Group Members: # TODO - Eric Zhao, Eric Lee, Dennis Chan
"""

# DO NOT CHANGE OR REMOVE THE FOLLOWING LINE
import random
import dungeon
import utilities
# DO NOT CHANGE OR REMOVE THE PRECEDING LINE


# CONSTANTS --- DO NOT CHANGE THESE VALUES ANYWHERE
WEREWOLF_SYMBOL_NORMAL: str = 'W'
WEREWOLF_SYMBOL_STUNNED: str = 'w'
WEREWOLF_SYMBOL_DEAD: str = 'm'
WEREWOLF_MAX_DAMAGE: int = 5
WEREWOLF_POST_ATTACK_MIN_TELEPORT_DISTANCE: int = 6
WEREWOLF_PICTURE_WIDTH: int = 36
WEREWOLF_PICTURE_HEIGHT: int = 12


# MEMBER VARIABLES --- DO NOT CHANGE INITIAL VALUES, BUT YOU CAN ASSIGN NEW VALUES ELSEWHERE IN CODE
x: int = -1
y: int = -1
health: int = 0
stunned_count: int = 0
skip_turn: bool = False


def is_alive() -> bool:
    """
    Tells whether the werewolf is alive.
    :return: bool, True if health is greater than zero, or False if not
    """
    return health > 0


def is_stunned() -> bool:
    """
    Tells whether werewolf is stunned.
    :return: bool, True if stunned_count is greater than zero, or False if not
    """
    return stunned_count > 0


def get_symbol() -> str:
    """
    Returns the symbol that should be used to represent the werewolf's physical state.
    If the werewolf is dead, returns WEREWOLF_SYMBOL_DEAD.
    If the werewolf is alive and stunned, returns WEREWOLF_SYMBOL_STUNNED.
    If the werewolf is alive and not stunned, returns WEREWOLF_SYMBOL_NORMAL.
    :return: str, single character representing werewolf's physical state
    """
    if not is_alive():
        return WEREWOLF_SYMBOL_DEAD
    if is_stunned():
        return WEREWOLF_SYMBOL_STUNNED
    return WEREWOLF_SYMBOL_NORMAL


def do_hit(points_of_damage: int) -> int:
    """
    Applies damage to werewolf's health, increases stun count, and returns the health value.
    :param points_of_damage: int, points of damage to remove from health
    :return: int, health after damage is applied
    """
    global health, stunned_count
    health = max(health - points_of_damage, 0)
    stunned_count += 2
    return health


def _flip_boolean_coin() -> bool:
    """Randomly returns either True or False."""
    return random.choice([True, False])


def do_next_move(player_x: int, player_y: int):
    """
    Perform the werewolf's next move.
    :param player_x: int, x coordinate of where the werewolf thinks the player is
    :param player_y: int, y coordinate of where the werewolf thinks the player is
    """
    global x, y, stunned_count, skip_turn  # DO NOT REMOVE --- ALLOWS YOU TO ACCESS MEMBER VARIABLES DEFINED ABOVE

    if not is_alive():
        return
    if skip_turn:
        skip_turn = False
        return
    if is_stunned():
        stunned_count -= 1
        return

    delta_x = player_x - x  # distance from werewolf to player in X direction
    delta_y = player_y - y  # distance from werewolf to player in Y direction

    possible_next_x = x + utilities.sign(delta_x)  # one square closer to player in X direction
    possible_next_y = y + utilities.sign(delta_y)  # one square closer to player in Y direction

    is_x_direction_move_possible = delta_x != 0 and is_open_space(possible_next_x, y)
    is_y_direction_move_possible = delta_y != 0 and is_open_space(x, possible_next_y)

    if is_x_direction_move_possible and not is_y_direction_move_possible:
        x = possible_next_x  # If werewolf can only move horizontally, then do so.
    elif not is_x_direction_move_possible and is_y_direction_move_possible:
        y = possible_next_y  # If werewolf can only move vertically, then do so.
    elif is_x_direction_move_possible and is_y_direction_move_possible:
        if abs(delta_x) > abs(delta_y):
            x = possible_next_x  # If werewolf can move in both directions but is closer horizontally, move horizontally.
        elif abs(delta_x) < abs(delta_y):
            y = possible_next_y  # If werewolf can move in both directions but is closer vertically, move vertically.
        else:
            # If werewolf can move in both directions and is equally close to the player horizontally and vertically, randomly pick whether to move horizontally or vertically.
            randomly_pick_x = _flip_boolean_coin()
            if randomly_pick_x:
                x = possible_next_x
            else:
                y = possible_next_y


def is_open_space(possible_x: int, possible_y: int) -> bool:
    """
    Tells whether the map square at location (possible_x, possible_y) is an open space for the werewolf.
    An open space is a type of square that the werewolf can walk over or through.
    The werewolf can walk through empty squares, step on a key, step on a pebble, step on multiple pebbles,
    walk on a free plank, walk across set planks, and step on free rope.
    :param possible_x: int, horizontal index in map
    :param possible_y: int, vertical index in map
    :return: bool, True if werewolf can walk over or through this location, or False otherwise
    """
    map_square = dungeon.get_map_square(possible_x, possible_y)
    return map_square in [
        dungeon.MAP_SQUARE_EMPTY,
        dungeon.MAP_SQUARE_KEY,
        dungeon.MAP_SQUARE_PEBBLE,
        dungeon.MAP_SQUARE_PEBBLES,
        dungeon.MAP_SQUARE_PLANK,
        dungeon.MAP_SQUARE_PLANK_SET,
        dungeon.MAP_SQUARE_ROPE,
        dungeon.MAP_SQUARE_ROPE_TIED
    ]
