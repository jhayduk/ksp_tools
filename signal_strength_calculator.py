"""
    signal_strength_calculator.py

    Calculates the signal strength between two antenna arrays.

    The code assumes that an antenna array consists of one or more of the
    same antennas
"""
from ksp_utils import get_antenna_constants
import questionary
from rich import print

def get_number_of_antennas(antenna_constants: dict, which_array: str) -> int:
    """
    Get, from the user, the number of antennas an array will contain.
    which_array is expected to be the string "first" or "second", and
    the function will return a 1 if the antenna_constants are for s
    tracking station.

    This is specific to the signal_strength_calculator and adds a space to
    the front of the prompt because questionary is used to select the antenna
    and it always adds a space.
    """
    if antenna_constants["singular_name"].startswith("Tracking Station"):
        antenna_number = 1
    else:
        while True:
            antenna_number = int(input(f" How many {antenna_constants['plural_name']} are in the {which_array} array (this must be > 0) ? "))
            if antenna_number > 0:
                break
    return antenna_number

def main():
    print("Calculate the signal strength between two arrays of antennas. Each array consists")
    print("of one or more of the same antennas, and the Tracking Station can be selected as")
    print("one end of the connection.")
    print()

    first_antenna_constants = get_antenna_constants("that will be used in the first array")
    first_antenna_count = get_number_of_antennas(first_antenna_constants, "first")
    second_antenna_constants = get_antenna_constants("that will be used in the second array")
    second_antenna_count = get_number_of_antennas(second_antenna_constants, "second")


if __name__ == "__main__":
    main()
