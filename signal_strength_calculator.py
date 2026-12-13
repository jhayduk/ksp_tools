"""
    signal_strength_calculator.py

    Calculates the signal strength between two antenna arrays.

    The code assumes that an antenna array consists of one or more of the
    same antennas
"""
from antenna_range_calculator import maximum_antenna_range_m
from ksp_utils import get_antenna_name_and_constants, get_number_of_antennas
from rich import print


def signal_strength(
    first_array_antenna_name: str,
    first_array_antenna_count: int,
    second_array_antenna_name: str,
    second_array_antenna_count: int,
    distance_between_arrays_m: float
) -> float:
    """
    Returns the signal strength, as a decimal value, of two antenna arrays
    which are a given distance apart. Each antenna array is assumed to consist
    of one or more of the same antenna.

    The names of the antennas are assumed to be key names of the
    antenna_constants.json file, which are the same as the names used by the
    game and are as shown in the offcial wiki.

    For control, any value > 0 is enough. For science bonuses, and value ≥ 0.82
    yields the maximum bonus.
    """

    d = distance_between_arrays_m
    R = maximum_antenna_range_m(
        first_array_antenna_name,
        first_array_antenna_count,
        second_array_antenna_name,
        second_array_antenna_count)
    x = 1 - (d / R)

    return (-2 * (x ** 3)) + (3 * (x ** 2))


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
    print("Note that for remote probe contol > 0 is all that is needed. For maxium scientific")
    print("bonus, ≥ 82% is all that is needed.")
    print()

    first_antenna_name, first_antenna_constants = get_antenna_name_and_constants("that will be used in the first array")
    first_antenna_count = get_number_of_antennas(first_antenna_constants, "first")
    second_antenna_name, second_antenna_constants = get_antenna_name_and_constants("that will be used in the second array")
    second_antenna_count = get_number_of_antennas(second_antenna_constants, "second")
    distance = _get_distance_between_antennas()
    signal_strength_percent = signal_strength(
        first_antenna_name,
        first_antenna_count,
        second_antenna_name,
        second_antenna_count,
        distance
    ) * 100
    
    print()
    print(f"The signal strength between the two antenna arrays is {round(signal_strength_percent)}%")


if __name__ == "__main__":
    main()
