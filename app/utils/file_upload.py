import os
import uuid

from fastapi import UploadFile


UPLOAD_DIR = "app/uploads"


async def save_upload_file(
    file: UploadFile,
    folder: str,
) -> str:

    allowed_types = {
        "image/jpeg",
        "image/png",
        "image/webp",
    }

    if file.content_type not in allowed_types:
        raise ValueError(
            "Only JPG, PNG and WEBP images are allowed"
        )

    content = await file.read()

    max_size = 5 * 1024 * 1024

    if len(content) > max_size:
        raise ValueError(
            "File size must be less than 5MB"
        )

    folder_path = os.path.join(
        UPLOAD_DIR,
        folder,
    )

    os.makedirs(
        folder_path,
        exist_ok=True,
    )

    extension = os.path.splitext(
        file.filename or ""
    )[1]

    filename = f"{uuid.uuid4()}{extension}"

    file_path = os.path.join(
        folder_path,
        filename,
    )

    with open(file_path, "wb") as buffer:
        buffer.write(content)

    return filename