import os
from docx2pdf import convert

# Current directory
current_dir = os.getcwd()

# Find all Word files
for file in os.listdir(current_dir):

    if file.endswith(".docx"):

        print(f"Converting: {file}")

        # Convert Word to PDF
        convert(file)

        print(f"Successfully converted: {file}")

print("All Word files converted to PDF!")
