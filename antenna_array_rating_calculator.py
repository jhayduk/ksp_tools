"""
    antenna_array_rating_calculator.py

    Calculates the effective rating of an array of the same antennas.
"""
import humanize
from ksp_utils import get_antenna_constants, get_antenna_name_and_constants
from rich import print

def _get_number_of_antennas(antenna_constants: dict, which_array: str | None = None) -> int:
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
                antenna_number = int(input(f" How many {antenna_constants['plural_name']} are in the{f' {which_array}' if which_array else ''} array (this must be > 0) ? "))
            except:
                antenna_number = None

            if antenna_number is not None and antenna_number > 0:
                break
    return antenna_number


def effective_antenna_rating_m (antenna_name: str, number_of_antennas: int) -> float:
    """
    Given the name of an antenna from the antenna_constants.py file, and the number
    of those antennas in the array, returns the effective antenna rating for the
    array as a whole.

    This function assumes that the name and number are valid.
    """
    antenna_constants = get_antenna_constants(antenna_name)

    p = antenna_constants['rating']
    n = number_of_antennas
    c = antenna_constants['combinability_exponent'] if antenna_constants['combinability_exponent'] else 1

    return p if n == 1 else p * (n ** c)

def main():
    print("Calculate the effective power rating of an array of the same antennas.")
    print()

    name, constants = get_antenna_name_and_constants("that the array will consist of")
    count = _get_number_of_antennas(constants)

    power = effective_antenna_rating_m(name, count)
    
    printable_name = constants['singular_name'] if count == 1 else constants['plural_name']
    print()
    print(f"The effective rating of {humanize.apnumber(count)} {printable_name} is {humanize.metric(power)}")


if __name__ == "__main__":
    main()
