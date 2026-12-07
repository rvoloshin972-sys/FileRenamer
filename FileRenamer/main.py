from pathlib import Path
folder = Path(__file__).parent / "TestFiles"

def rename_files():
    if not folder.exists():
        print(f"Папку не знайдено: {folder}")
        return
    files = (sorted
	(
        [file for file in folder.iterdir() if file.is_file()],
        key=lambda file: file.name.lower()
    ))

    if not files:
        print("У папці немає файлів для перейменування.")
        return
    prefix = input("Введіть нову назву файлів: ").strip()

    if not prefix:
        print("Назва не може бути порожньою.")
        return
    planned_names = []
    counter = 1

    for file in files:
        new_name = f"{prefix}_{counter:03d}{file.suffix}"
        target = folder / new_name
        if target.exists() and target != file:
            print(f"Не можна перейменувати: {new_name}")
            print("Файл із такою назвою вже існує.")
            return
        planned_names.append((file, target))
        counter += 1
    print("\nПопередній перегляд перейменування:")

    for old_file, new_file in planned_names:
        print(f"{old_file.name} -> {new_file.name}")

    answer = input("\nВиконати перейменування? (так/ні): ")
    if answer.strip().lower() not in ("так", "т", "yes", "y"):
        print("Перейменування скасовано.")
        return
    temporary_files = []
    renamed_count = 0
    try:
        for index, (old_file, new_file) in enumerate(planned_names):
            temporary = folder / f".__renaming_temp_{index}__"

            while temporary.exists():
                temporary = folder / f".__renaming_temp_{index}_{renamed_count}__"
                renamed_count += 1

            old_file.rename(temporary)
            temporary_files.append((temporary, new_file))

        for temporary, new_file in temporary_files:
            temporary.rename(new_file)
            renamed_count += 1

        print(f"\nГотово! Перейменовано файлів: {len(planned_names)}")

    except OSError as error:
        print(f"\nПомилка під час перейменування: {error}")
        print("Перевірте вміст папки TestFiles.")

if __name__ == "__main__":
    rename_files()
