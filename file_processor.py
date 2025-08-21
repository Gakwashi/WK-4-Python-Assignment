import os

filename = "welcome.txt"

# # Step 1: Create and write content to the file
# with open(filename, "w") as file:
#     file.write("Hello Stacy,\n")
#     file.write("Welcome to your Python journey!\n")
#     file.write("You're doing great—keep learning and building.\n")
#     file.write("Python makes file handling easy and powerful.\n")
#     file.write("Keep practicing and you'll master it in no time!\n")

# # Step 2: Read and display the content
# if os.path.exists(filename):
#     with open(filename, "r") as file:
#         content = file.read()
#         if content.strip():  # Check if there's actual content
#             print("✅ File content:\n")
# #             print(content)
#         else:
#             print("⚠️ File is empty.")
# else:
#     print(f"❌ File '{filename}' not found.")

# def read_file(filename):
#     try:
#         with open(filename, "r") as file:
#             content = file.read()
#             if not content.strip():
#                 print("⚠️ The file exists but is empty.")
#                 return None
#             return content
#     except FileNotFoundError:
#         print(f"❌ Error: File '{filename}' not found.")
#     except IOError:
#         print(f"⚠️ Error: Could not read file '{filename}'.")
#     return None

# def write_modified_file(original_content, new_filename):
#     try:
#         modified_content = original_content.upper()  # Modify as needed
#         with open(new_filename, "w") as file:
#             file.write(modified_content)
#         print(f"✅ Modified content written to '{new_filename}'.")
#     except IOError:
#         print(f"❌ Error: Could not write to file '{new_filename}'.")

# def main():
#     filename = input("📂 Enter the filename to read: ").strip()
#     content = read_file(filename)

#     if content:
#         new_filename = input("📝 Enter the filename to save modified content: ").strip()
#         write_modified_file(content, new_filename)

# if __name__ == "__main__":
#     main()



# import os

# filename = "sample.txt"

# # Step 1: Create and write content to the file
# with open(filename, "w") as file:
#     file.write("Hello,\n")
#     file.write("Welcome to my Python journey!\n")
#     file.write("This is a complex course but I'll keep trying.\n")
#     file.write("Practicing and deep learning is the plan.\n")

# # Step 2: Read and display the content
# if os.path.exists(filename):
#     with open(filename, "r") as file:
#         content = file.read()
#         if content.strip():  # Check if there's actual content
#             print("✅ File content:\n")
#             print(content)
#         else:
#             print("⚠️ File is empty.")
# else:
#     print(f"❌ File '{filename}' not found.")


def read_file(filename):
    try:
        with open(filename, "r") as file:
            content = file.read()
            if not content.strip():
                print("⚠️ The file exists but is empty.")
                return None
            return content
    except FileNotFoundError:
        print(f"❌ Error: File '{filename}' not found.")
    except IOError:
        print(f"⚠️ Error: Could not read file '{filename}'.")
    return None

def write_modified_file(original_content, new_filename):
    try:
        modified_content = original_content.upper()  # Modify as needed
        with open(new_filename, "w") as file:
            file.write(modified_content)
        print(f"✅ Modified content written to '{new_filename}'.")
    except IOError:
        print(f"❌ Error: Could not write to file '{new_filename}'.")

def main():
    filename = input("📂 Enter the filename to read: ").strip()
    content = read_file(filename)

    if content:
        new_filename = input("📝 Enter the filename to save modified content: ").strip()
        write_modified_file(content, new_filename)

if __name__ == "__main__":
    main()
