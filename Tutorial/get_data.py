# Developed based on this notebook: https://nbviewer.org/github/microsoft/AIforEarthDataSets/blob/main/data/noaa-hrrr.ipynb

import io
import sys
import requests
import argparse

def get_filename(args):
    cycle = str(args.date)[9:]
    product = args.product.lower()
    files = []
    for hour in args.fh:
        files.append(f"hrrr.t{cycle:02}z.{product}{hour:02}.grib2")
    return files

def get_date(args):
    return str(args.date)[:8]

def get_data(args):
    blob_container = "https://noaahrrr.blob.core.windows.net/hrrr"
    sector = "conus"
    files = get_filename(args)
    date = get_date(args)
    for file in files:
        filename = f"{date}.{file}"
        print(f"Downloading {filename}")
        url = f"{blob_container}/hrrr.{date}/{sector}/{file}"
        r = requests.get(url)
        if r.status_code == 200:
            with open(filename, mode="wb") as file:
                file.write(r.content)
        else:
            print(f"Could not download {filename}!")

def parse_args(args):

    parser = argparse.ArgumentParser(
        description="Utility for retrieving HRRR data"
    )
    parser.add_argument(
        "--date", "-d", 
        dest="date", 
        required=True, 
        help="Date of requested data in YYYYMMDDHH format", 
        type=int
    )
    parser.add_argument(
        "--product", "-p", 
        dest="product", 
        required=True, 
        help="Product type (e.g., \"wrfsfcf\", \"wrfprsf\")", 
        type=str,
        choices=["wrfsfcf", "wrfprsf", "wrfnatf", "wrfsubhf"]
    )

    parser.add_argument(
        "--fhour", "-f", 
        dest="fh", 
        help="Forecast hours", 
        nargs='*',
        default = 0,
        type=int
    )

    args = parser.parse_args()
    
    return args

if __name__ == "__main__":
    args = parse_args(sys.argv[1:])
    get_data(args)

