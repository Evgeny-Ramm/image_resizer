#!/usr/bin/env python3
# -*- coding: utf-8 -*-

# image_resizer.py
# Изменение размера изображений с цветным выводом, поддержкой форматов и сохранением пропорций.

import os
import argparse
from PIL import Image
from colorama import init, Fore, Style

init(autoreset=True)

def resize_image(input_path, output_path, size, keep_ratio=False, quality=85):
    img = Image.open(input_path)
    if keep_ratio:
        img.thumbnail(size, Image.Resampling.LANCZOS)
    else:
        img = img.resize(size, Image.Resampling.LANCZOS)

    format_map = {
        '.jpg': 'JPEG',
        '.jpeg': 'JPEG',
        '.png': 'PNG',
        '.webp': 'WEBP',
        '.bmp': 'BMP',
        '.tiff': 'TIFF',
    }
    ext = os.path.splitext(output_path)[1].lower()
    img_format = format_map.get(ext, 'JPEG')
    save_kwargs = {'quality': quality} if img_format in ('JPEG', 'WEBP') else {}
    img.save(output_path, format=img_format, **save_kwargs)
    print(f"{Fore.GREEN}Сохранено: {output_path}{Style.RESET_ALL}")

def main():
    parser = argparse.ArgumentParser(description="изменение размера изображений")
    parser.add_argument("directory", help="папка с изображениями")
    parser.add_argument("-o", "--output", default="resized", help="папка для сохранения")
    parser.add_argument("--width", type=int, required=True, help="ширина")
    parser.add_argument("--height", type=int, required=True, help="высота")
    parser.add_argument("--keep-ratio", action="store_true", help="сохранять пропорции")
    parser.add_argument("--quality", type=int, default=85, help="качество (1-100)")
    parser.add_argument("--format", help="формат (jpg, png, webp, bmp, tiff)")
    args = parser.parse_args()

    os.makedirs(args.output, exist_ok=True)
    size = (args.width, args.height)

    for f in os.listdir(args.directory):
        if f.lower().endswith(('.jpg', '.jpeg', '.png', '.gif', '.bmp', '.tiff', '.webp')):
            input_path = os.path.join(args.directory, f)
            if args.format:
                ext = '.' + args.format.lower()
                name = os.path.splitext(f)[0]
                output_path = os.path.join(args.output, name + ext)
            else:
                output_path = os.path.join(args.output, f)

            try:
                resize_image(input_path, output_path, size, args.keep_ratio, args.quality)
            except Exception as e:
                print(f"{Fore.RED}Ошибка обработки {f}: {e}{Style.RESET_ALL}")

    print(f"{Fore.CYAN}Готово!{Style.RESET_ALL}")

if __name__ == "__main__":
    main()
