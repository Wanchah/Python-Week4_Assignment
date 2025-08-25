def process_file():
    print("📂 Welcome to your File Modifier Tool!")
    filename = input("Please enter the name of the file you'd like to read: ")

    try:
        # Try to open and read the file
        with open(filename, "r") as file:
            original_content = file.read()

        # Modify the content — here we convert it to uppercase
        modified_content = original_content.upper()

        # Save the modified content to a new file
        with open("modified_output.txt", "w") as new_file:
            new_file.write(modified_content)

        print("\n✅ Done! Your modified file has been saved as 'modified_output.txt'.")
        print("You can open it now and see the changes.")

    except FileNotFoundError:
        print(f"\n❌ Oops! The file '{filename}' doesn't seem to exist. Double-check the name and try again.")
    except PermissionError:
        print(f"\n🚫 Permission denied. You might not have access to read '{filename}'.")
    except Exception as e:
        print(f"\n⚠️ Something went wrong: {e}")

# Run the function
process_file()