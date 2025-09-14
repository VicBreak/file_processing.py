# File Handling Challenge
def process_file():
    with open('input.txt', 'r') as infile:
        content = infile.read()
        modified_content = content.upper()
        word_count = len(content.split())
    with open('output.txt', 'w') as outfile:
        outfile.write('=== MODIFIED CONTENT:===\n\n')
        outfile.write(modified_content)
        outfile.write(f'\nWORD COUNT: {word_count}\n')

print("File has been modified and saved as output.txt")

process_file()

# Error Handling Challenge
def read_file_with_error_handling():
    filename = input("Enter the filename to read: ")

    try:
        with open(filename, 'r') as infile:
            content = infile.read()
            print('\n File content:\n')
            print(content)

    except FileNotFoundError:
        print(f"Error: The file '{filename}' does not exist.")
    
    except PermissionError:
        print(f"Error: You do not have permission to read the file '{filename}'.")

    except IOError:
        print("Error: An I/O error occurred.")