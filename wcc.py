
try:
    with open("input.txt", 'r') as infile:
        content = infile.read()
        print(content)
    upperText = content.upper()

    word_count = len(content.split())
    
    with open("output.txt", 'w', encoding="utf-8") as outfile:
        outfile.write(upperText)
        outfile.write("\n\n")
        outfile.write(f"Number of words: {word_count}")
        
    print(f"File processed successfully. input.txt written to output.txt")
except FileNotFoundError:
    print(f"Error: The file input.txt does not exist.")
except Exception as e:
    print(f"An error occurred: {e}")