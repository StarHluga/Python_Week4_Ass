def process_file():
    # Prompt the user for filenames
    input_file = input("Enter the input filename (e.g., input.txt): ").strip()
    output_file = input("Enter the output filename (e.g., output.txt): ").strip()

    try:
        # Read the content of input file
        with open(input_file, "r", encoding="utf-8") as infile:
            content = infile.read()
        
        # Convert text to uppercase
        upper_content = content.upper()
        
        # Count number of words
        word_count = len(content.split())
        
        # Write uppercase content to output file
        with open(output_file, "w", encoding="utf-8") as outfile:
            outfile.write(upper_content)
            outfile.write("\n\n")  # separate with new lines
            outfile.write(f"Word Count: {word_count}")
        
        print(f"\nProcessing complete")
        print(f"Input saved to: {output_file}")
        print(f"Word Count: {word_count}")
    
    except FileNotFoundError:
        print(f"Error: The file '{input_file}' was not found.")

    except Exception as e:
        print(f"An error occurred: {e}")


process_file()