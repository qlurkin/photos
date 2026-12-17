from datetime import datetime
import sqlite3
import os
from config import LIBRARY_ROOT
import calendar

DB_FILE = os.path.join(LIBRARY_ROOT, "library.db")


def execute(sql: str):
    con = sqlite3.connect(DB_FILE)
    cur = con.cursor()
    cur.execute(sql)
    con.commit()
    con.close()


def insert_photo(
    path: str,
    thumbnail: str,
    width: int,
    height: int,
    size: int,
    datetime: datetime,
    latitude: float,
    longitude: float,
    camera: str,
    lens: str,
    exposure: str,
    iso: int,
    aperture: float,
    flash: str,
    focal: str,
    fov: str,
):
    con = sqlite3.connect(DB_FILE)
    cur = con.cursor()
    cur.execute(
        "INSERT INTO photos (path, thumbnail, width, height, size, datetime, latitude, longitude, camera, lens, exposure, iso, aperture, flash, focal, fov) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
        (
            path,
            thumbnail,
            width,
            height,
            size,
            datetime,
            latitude,
            longitude,
            camera,
            lens,
            exposure,
            iso,
            aperture,
            flash,
            focal,
            fov,
        ),
    )
    con.commit()
    con.close()


def select_photos(year: int, month: int):
    last_day = calendar.monthrange(year, month)[1]
    start = datetime(year, month, 1, 0, 0, 0)
    end = datetime(year, month, last_day, 23, 59, 59)
    con = sqlite3.connect(DB_FILE)
    cur = con.cursor()
    cur.execute(
        """
        SELECT * FROM photos
        WHERE date_taken BETWEEN ? AND ?
        """,
        (start, end),
    )
    rows = cur.fetchall()
    con.close()
    return rows


execute(
    """
    CREATE TABLE IF NOT EXISTS photos (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        path TEXT NOT NULL,
        thumbnail Text NOT NULL,
        width INT NOT NULL,
        height INT NOT NULL,
        size INT NOT NULL,
        datetime TEXT NOT NULL,
        latitude REAL,
        longitude REAL,
        camera TEXT,
        lens TEXT,
        exposure TEXT,
        iso INT,
        aperture REAL,
        flash TEXT,
        focal TEXT,
        fov TEXT
    )
    """
)
