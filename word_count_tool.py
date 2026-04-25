def analyze_file(filename):
    try:
        with open(filename, 'r') as file:
            text = file.read()

        # Line count
        lines = text.split('\n')
        line_count = len(lines)

        # Word count
        words = text.split()
        word_count = len(words)

        # Character count (including spaces)
        char_count = len(text)

        # Word frequency
        freq = {}
        for word in words:
            word = word.lower().strip(".,!?;:\"'()")  # clean words
            if word in freq:
                freq[word] += 1
            else:
                freq[word] = 1

        # Sort frequency (highest first)
        sorted_freq = sorted(freq.items(), key=lambda x: x[1], reverse=True)

        # Output
        print("\n📊 FILE ANALYSIS RESULT")
        print("-" * 30)
        print("Total Lines:", line_count)
        print("Total Words:", word_count)
        print("Total Characters:", char_count)

        print("\n🔝 Most Common Words:")
        for word, count in sorted_freq[:10]:  # top 10
            print(f"{word} : {count}")

    except FileNotFoundError:
        print("❌ File not found!")
    except Exception as e:
        print("❌ Error:", e)


# User Input
filename = input("Enter file name: ")
analyze_file(filename)