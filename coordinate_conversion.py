import csv
import re

def dms_to_decimal(degrees, minutes, seconds, direction):
    """
    Convert degrees, minutes, and seconds to decimal degrees.

    Args:
        degrees (int): Degrees
        minutes (int): Minutes
        seconds (int): Seconds
        direction (str): Direction (N, S, E, W)

    Returns:
        float: Decimal degrees
    """
    decimal_degrees = degrees + (minutes / 60) + (seconds / 3600)
    if direction == 'S' or direction == 'W':
        decimal_degrees = -decimal_degrees
    return decimal_degrees


def convert_coordinates_with_longitude(coordinates):
    """
    Convert a list of coordinates from degrees, minutes, and seconds to decimal degrees.

    Args:
        coordinates (list): List of coordinates in the format (degrees, minutes, seconds, direction, longitude_degrees, longitude_minutes, longitude_seconds)

    Returns:
        list: List of decimal coordinates in the format (latitude, longitude)
    """
    decimal_coordinates = []
    for coordinate in coordinates:
        match = re.match(r"(\d+)°(\d+)\'(\d+)\"([NS])\s+(\d+)°(\d+)\'(\d+)\"([EW])", coordinate)
        if match:
            degrees, minutes, seconds, direction, longitude_degrees, longitude_minutes, longitude_seconds, longitude_direction = match.groups()
            decimal_coordinates.append((dms_to_decimal(int(degrees), int(minutes), int(seconds), direction), dms_to_decimal(int(longitude_degrees), int(longitude_minutes), int(longitude_seconds), longitude_direction)))
    return decimal_coordinates


def read_coordinates_from_csv(filename):
    """
    Read coordinates from a CSV file.

    Args:
        filename (str): Name of the CSV file

    Returns:
        list: List of coordinates
    """
    coordinates = []
    with open(filename, 'r') as file:
        reader = csv.reader(file)
        for row in reader:
            coordinates.append(row[0])
    return coordinates


# Example usage
filename = 'new.csv'
coordinates = read_coordinates_from_csv(filename)
decimal_coordinates = convert_coordinates_with_longitude(coordinates)

for coordinate in decimal_coordinates:
    print(f"Latitude: {coordinate[0]}, Longitude: {coordinate[1]}")

decimal_coordinates