#!/usr/bin/env python3

import argparse
import pandas as pd
from pyproj import Transformer


def main():
    parser = argparse.ArgumentParser(
        description="Convert UTM Zone 28N (WGS84) coordinates to decimal latitude/longitude."
    )
    parser.add_argument("input_csv", help="Input CSV file")
    parser.add_argument("output_csv", help="Output CSV file")
    parser.add_argument(
        "--easting-col",
        default="Easting",
        help="Name of the easting column (default: Easting)",
    )
    parser.add_argument(
        "--northing-col",
        default="Northing",
        help="Name of the northing column (default: Northing)",
    )
    args = parser.parse_args()

    # Read CSV
    df = pd.read_csv(args.input_csv)

    # UTM Zone 28N (WGS84) -> WGS84 latitude/longitude
    transformer = Transformer.from_crs(
        "EPSG:32628",  # WGS84 / UTM zone 28N
        "EPSG:4326",   # WGS84 lat/lon
        always_xy=True
    )

    # Convert coordinates
    lon, lat = transformer.transform(
        df[args.easting_col].values,
        df[args.northing_col].values
    )

    # Add new columns
    df["Longitude"] = lon
    df["Latitude"] = lat

    # Write output
    df.to_csv(args.output_csv, index=False)


if __name__ == "__main__":
    main()
