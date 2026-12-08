"""
    signal_strength_calculator.py

    Calculates the signal strength between two antenna arrays.

    The code assumes that an antenna array consists of one or more of the
    same antennas
"""
from ksp_utils import get_antenna_name_and_constants
from rich import print

def _get_number_of_antennas(antenna_constants: dict, which_array: str) -> int:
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
            try:
                antenna_number = int(input(f" How many {antenna_constants['plural_name']} are in the {which_array} array (this must be > 0) ? "))
            except:
                antenna_number = None

            if antenna_number is not None and antenna_number > 0:
                break
    return antenna_number

def _get_distance_between_antennas() -> float:
    """
    Gets, from the user, the distance, in meters, between the two antenna arrays.
    Checks that the distance is positive, but does not, otherwise, validate the
    answer.
    """
    while True:
        try:
            distance = float(input(" Enter the distance, in meters, between the two antenna arrays (this must be a positive integer or float) ? "))
        except:
            distance = None

        if distance is not None and distance >= 0:
            break
    return distance

def main():
    print("Calculate the signal strength between two arrays of antennas. Each array consists")
    print("of one or more of the same antennas, and the Tracking Station can be selected as")
    print("one end of the connection.")
    print()

    first_antenna_name, first_antenna_constants = get_antenna_name_and_constants("that will be used in the first array")
    first_antenna_count = _get_number_of_antennas(first_antenna_constants, "first")
    second_antenna_name, second_antenna_constants = get_antenna_name_and_constants("that will be used in the second array")
    second_antenna_count = _get_number_of_antennas(second_antenna_constants, "second")
    distance = _get_distance_between_antennas()
    # TODO -v Take this out - debug statements
    print(first_antenna_name, "$", first_antenna_constants, "$", first_antenna_count)
    print(second_antenna_name, "$", second_antenna_constants, "$", second_antenna_count)
    print(distance)
    # TODO -^ Take this out - debug statements


if __name__ == "__main__":
    main()
