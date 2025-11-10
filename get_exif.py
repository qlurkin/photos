from subprocess import run
import json
from datetime import datetime
from config import EXIF_EXTRACTOR_VERSION


def get_exif(path: str):
    res = run(["exiftool", "-json", path], capture_output=True)
    exif_data = json.loads(res.stdout)[0]
    date, time = exif_data["DateTimeOriginal"].split(" ")
    tz = exif_data["OffsetTimeOriginal"]
    date = "-".join(date.split(":"))
    dt = datetime.fromisoformat(f"{date}T{time}{tz}")

    return {
        "exif_extractor_version": EXIF_EXTRACTOR_VERSION,
        "camera": f"{exif_data['Make']}, {exif_data['Model']}",
        "lens": f"{exif_data['LensMake']}, {exif_data['LensModel']}",
        "orientation": exif_data["Orientation"],
        "exposure": exif_data["ShutterSpeed"],
        "iso": exif_data["ISO"],
        "datetime": dt,
        "aperture": exif_data["Aperture"],
        "flash": exif_data["Flash"],
        "focal": exif_data["FocalLength"],
        "latitude": exif_data["GPSLatitude"],
        "longitude": exif_data["GPSLongitude"],
        "altitude": exif_data["GPSAltitude"],
        "fov": exif_data["FOV"],
    }
