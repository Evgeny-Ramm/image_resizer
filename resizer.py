from pathlib import Path
from PIL import Image

def main():
    folder = input("Введите путь к папке с картинками: ").strip()
    folder = Path(folder).expanduser()
    if not folder.is_dir():
        print("Ошибка: папка не существует")
        return
    
    new_size = (800, 600)

    for f in folder.iterdir():
        if f.is_file() and f.suffix.lower() in ['.jpg', '.jpeg', '.png']:
            print(f"Картинка: {f.name}")
            img = Image.open(f)
            print(f"  Размер: {img.size}")
            img_resized = img.resize(new_size)
            new_name = f.stem + "_resized" + f.suffix
            new_path = f.parent / new_name
            img_resized.save(new_path)
            print(f" Сохранено: {new_name}")
            img.close()

if __name__ == "__main__":
    main()
