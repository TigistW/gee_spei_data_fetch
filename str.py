import os

# Define folder structure
folders = [
    "app/api",
    "app/scripts",
    "app/data",
    "app/cache",
]

# Define empty files to create
files = [
    "app/api/__init__.py",
    "app/api/spei_api.py",
    "app/api/gee_client.py",
    "app/scripts/generate_woreda_grid.py",
    "app/main.py",
    "app/requirements.txt",
    "app/README.md",
]

# Create folders
for folder in folders:
    os.makedirs(folder, exist_ok=True)
    print(f"Created folder: {folder}")

# Create empty files
for file in files:
    with open(file, "w") as f:
        pass
    print(f"Created file: {file}")

print("\n✅ Project folder structure created successfully!")
