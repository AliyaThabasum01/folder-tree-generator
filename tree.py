import os

def print_tree(path, prefix=""):
    if not os.path.exists(path):
        raise FileNotFoundError("Folder not found.")

    items = sorted(os.listdir(path))

    for index, item in enumerate(items):
        item_path = os.path.join(path, item)
        connector = "└── " if index == len(items) - 1 else "├── "

        print(prefix + connector + item)

        if os.path.isdir(item_path):
            extension = "    " if index == len(items) - 1 else "│   "
            print_tree(item_path, prefix + extension)
