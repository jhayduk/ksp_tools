"""
    antenna_array_rating_calculator.py

    Calculates the effective rating of an array of the same antennas.
"""
import humanize
from ksp_utils import (
    get_antenna_constants,
    get_antenna_name_and_constants,
    get_number_of_antennas,
)
from rich import print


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
    count = get_number_of_antennas(constants)

    power = effective_antenna_rating_m(name, count)
    
    printable_name = constants['singular_name'] if count == 1 else constants['plural_name']
    print()
    print(f"The effective rating of {humanize.apnumber(count)} {printable_name} is {humanize.metric(power)}")


if __name__ == "__main__":
    main()
