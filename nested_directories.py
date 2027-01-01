import os

nested_path = os.path.join("a", "b", "c")

os.makedirs(nested_path, exist_ok=True)
print(f"Nested directories '{nested_path}' created successfully.")