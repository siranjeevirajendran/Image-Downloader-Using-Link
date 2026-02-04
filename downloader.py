import pandas as pd
import requests
import os
from urllib.parse import urlparse

def download_images(excel_path, output_folder):

    df = pd.read_excel(excel_path)

    if 'ProductCode' not in df.columns:
        raise Exception("Excel must contain 'ProductCode' column")

    os.makedirs(output_folder, exist_ok=True)

    downloaded = 0

    # Detect all image columns automatically
    image_columns = [col for col in df.columns if "image" in col.lower()]

    if not image_columns:
        raise Exception("No Image columns found (Example: ImageURL1, ImageURL2, ImageURL3)")

    for _, row in df.iterrows():

        code = str(row['ProductCode']).strip()

        if not code:
            continue

        image_index = 0  # Track image number per product

        for col in image_columns:

            url = str(row[col]).strip()

            if url == "" or url.lower() == "nan":
                continue

            try:
                response = requests.get(url, timeout=10)

                if response.status_code == 200:

                    ext = os.path.splitext(urlparse(url).path)[1]
                    if ext == "":
                        ext = ".jpg"

                    # Naming logic
                    if image_index == 0:
                        filename = f"{code}{ext}"
                    else:
                        filename = f"{code}_{image_index}{ext}"

                    file_path = os.path.join(output_folder, filename)

                    with open(file_path, "wb") as f:
                        f.write(response.content)

                    downloaded += 1
                    image_index += 1

            except:
                continue

    return downloaded