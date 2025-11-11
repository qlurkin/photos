import sys

from PIL.Image import Resampling
from db import insert_photo
from scan_photo import scan_photo
import os
import shutil
from config import THUMBNAIL_LONG_SIDE, LIBRARY_ROOT


def add_photo(path: str):
    img, data = scan_photo(path)

    for k, v in data.items():
        if k != "faces":
            print(f"{k:30}:{v} [{type(v).__name__}]")

    if img.width > img.height:
        thumbnail_size = (
            THUMBNAIL_LONG_SIDE,
            int(THUMBNAIL_LONG_SIDE / img.width * img.height),
        )
    else:
        thumbnail_size = (
            int(THUMBNAIL_LONG_SIDE / img.height * img.width),
            THUMBNAIL_LONG_SIDE,
        )
    thumbnail = img.resize(thumbnail_size, resample=Resampling.LANCZOS)

    dt = data["datetime"]
    year = str(dt.year)
    month = str(dt.month)

    basename = os.path.basename(path)
    basename_thumbnail = os.path.splitext(basename)[0] + ".jpg"
    dest = os.path.join(LIBRARY_ROOT, "Photos", year, month)
    thumbnail_dest = os.path.join(LIBRARY_ROOT, "Thumbnail", year, month)
    os.makedirs(dest, exist_ok=True)
    os.makedirs(thumbnail_dest, exist_ok=True)

    shutil.copy(path, dest)
    thumbnail.save(os.path.join(thumbnail_dest, basename_thumbnail))

    insert_photo(
        os.path.join(dest, basename),
        os.path.join(thumbnail_dest, basename_thumbnail),
        data["width"],
        data["height"],
        data["size"],
        data["datetime"],
        data["latitude"],
        data["longitude"],
        data["camera"],
        data["lens"],
        data["exposure"],
        data["iso"],
        data["aperture"],
        data["flash"],
        data["focal"],
        data["fov"],
    )


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: add_photos photo1.jpg photo2.jpg ...")

    photos = sys.argv[1:]

    for photo in photos:
        add_photo(photo)
