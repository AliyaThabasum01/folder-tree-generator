from tree import print_tree

print("=" * 50)
print("🌳 Folder Tree Generator")
print("=" * 50)

path = input("Enter folder path: ")

try:
    print("\nFolder Structure:\n")
    print_tree(path)
except Exception as e:
    print("\n❌ Error:", e)
