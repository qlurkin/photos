import os
from PIL import Image
from pillow_heif import register_heif_opener
from get_exif import get_exif
from get_faces import get_faces
from config import FACES_EXTRACTOR_VERSION


register_heif_opener()


def scan_photo(path: str):
    size = os.path.getsize(path)
    img = Image.open(path)
    data = get_exif(path)
    data["faces"] = get_faces(img)
    data["faces_extractor_version"] = FACES_EXTRACTOR_VERSION
    data["width"] = img.width
    data["height"] = img.height
    data["size"] = size
    return img, data
