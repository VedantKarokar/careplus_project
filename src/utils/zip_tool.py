from zipfile import ZipFile
from io import BytesIO


def create_zip(filepath: str, filename: str):
    with ZipFile(file=filename, mode="w") as zpf:
        zpf.write(filename=filepath)
        check = zpf.testzip()
    return check
