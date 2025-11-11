from subprocess import run
import json
from datetime import datetime
from config import EXIF_EXTRACTOR_VERSION


def get_exif(path: str):
    res = run(
        ["exiftool", "-json", "-c", "%+.14f", "-d", "%Y-%m-%dT%H:%M:%S", path],
        capture_output=True,
    )
    exif_data = json.loads(res.stdout)[0]
    dt = datetime.fromisoformat(
        f"{exif_data['DateTimeOriginal']}{exif_data['OffsetTimeOriginal']}"
    )

    return {
        "exif_extractor_version": EXIF_EXTRACTOR_VERSION,
        "camera": f"{exif_data['Make']}, {exif_data['Model']}",
        "lens": f"{exif_data['LensMake']}, {exif_data['LensModel']}",
        "exposure": exif_data["ShutterSpeed"],
        "iso": exif_data["ISO"],
        "datetime": dt,
        "aperture": exif_data["Aperture"],
        "flash": exif_data["Flash"],
        "focal": exif_data["FocalLength"],
        "latitude": float(exif_data["GPSLatitude"]),
        "longitude": float(exif_data["GPSLongitude"]),
        "altitude": exif_data["GPSAltitude"],
        "fov": exif_data["FOV"],
    }
