# Complete Program: File Read, Modify, Write + Error Handling

def modify_content(content):
    # Example modification: convert to uppercase
    return content.upper()

def main():
    filename = input("Enter the filename to read: ")

    try:
        # Try to open and read the file
        with open(filename, "r") as infile:
            original_content = infile.read()

        # Modify the content
        modified_content = modify_content(original_content)

        # Write to a new file
        with open("modified_output.txt", "w") as outfile:
            outfile.write(modified_content)

        print("\n✅ Success! Modified content has been written to 'modified_output.txt'.")

    except FileNotFoundError:
        print("❌ Error: File not found. Please check the filename and try again.")
    except PermissionError:
        print("❌ Error: You don't have permission to read this file.")
    except Exception as e:
        print(f"❌ An unexpected error occurred: {e}")

if __name__ == "__main__":
    main()