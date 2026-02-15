#!/usr/bin/env python3
"""
WebP to PNG Converter
Downloads a WebP image from a URL and converts it to PNG format.
"""

import sys
import os
from pathlib import Path
from urllib.parse import urlparse
import requests
from PIL import Image
from io import BytesIO
from rembg import remove


def download_webp(url):
    """Download WebP image from URL."""
    try:
        print(f"Downloading from: {url}")
        headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"
        }
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()
        return BytesIO(response.content)
    except requests.RequestException as e:
        print(f"Error downloading image: {e}")
        sys.exit(1)


def convert_webp_to_png(webp_file, output_path, size):
    """Convert WebP image to PNG with background removed."""
    try:
        print("Converting WebP to PNG...")
        image = Image.open(webp_file)
        print("Removing background...")
        image = remove(image)
        image = image.resize((size, size), Image.LANCZOS)
        image.save(output_path, "PNG")
        print(f"Successfully saved: {output_path}")
    except Exception as e:
        print(f"Error converting image: {e}")
        sys.exit(1)


def main():
    # Get URL from command line or prompt user
    if len(sys.argv) > 1:
        url = sys.argv[1]
    else:
        url = input("Enter the WebP image URL: ").strip()
    
    if not url:
        print("Error: URL cannot be empty")
        sys.exit(1)
    
    # Get output size
    size_input = input("Enter output size (default 1000): ").strip()
    size = int(size_input) if size_input else 1000

    # Download the image
    webp_file = download_webp(url)
    
    # Generate output filename
    parsed_url = urlparse(url)
    filename = Path(parsed_url.path).stem or "image"
    output_filename = f"{filename}.png"
    
    # Create output directory if needed
    output_path = Path(output_filename)
    
    # Convert to PNG
    convert_webp_to_png(webp_file, output_path, size)
    print(f"\nDone! PNG saved as: {output_path.absolute()}")


if __name__ == "__main__":
    main()
