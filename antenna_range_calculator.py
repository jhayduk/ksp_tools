"""
    antenna_range_calculator.py

    Calculates the range between two antenna arrays.

    The code assumes that an antenna array consists of one or more of the
    same antennas
"""
from antenna_array_rating_calculator import effective_antenna_rating_m
import humanize
from ksp_utils import get_antenna_constants, get_antenna_name_and_constants, get_number_of_antennas
import math
from rich import print


def maximum_antenna_range_m(
        first_antenna_name: str,
        first_antenna_count: int,
        second_antenna_name: str,
        second_antenna_count: int,
) -> float:
    """
    Given the names and counts of the antennas in two separate arrays of antennas,
    return the range between them. This is calculated as the geometric mean of
    the power values of the two arrays.

    This function assumes that the names and counts are valid.
    """
    p1 = effective_antenna_rating_m(first_antenna_name, first_antenna_count)
    p2 = effective_antenna_rating_m(second_antenna_name, second_antenna_count)

    return math.sqrt(p1 * p2)



def main():
    print("Calculate the range between two arrays of antenna. Each array consists")
    print("of one or more of the same antennas, and the Tracking Station can be selected as")
    print("one end of the connection.")
    print()

    first_antenna_name, first_antenna_constants = get_antenna_name_and_constants("that will be used in the first array")
    first_antenna_count = get_number_of_antennas(first_antenna_constants, "first")
    second_antenna_name, second_antenna_constants = get_antenna_name_and_constants("that will be used in the second array")
    second_antenna_count = get_number_of_antennas(second_antenna_constants, "second")

    maximum_range_m = maximum_antenna_range_m(first_antenna_name, first_antenna_count, second_antenna_name, second_antenna_count)

    print()
    print(f"The maximum range between the two arrays is {humanize.metric(maximum_range_m)}m")


if __name__ == "__main__":
    main()
