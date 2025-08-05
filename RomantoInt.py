import tkinter as tk

def roman_to_int(s):
    rnums = {
        'I': 1,
        'V': 5,
        'X': 10,
        'L': 50,
        'C': 100,
        'D': 500,
        'M': 1000,
    }

    result = 0
    i = 0

    while i < len(s):
        if i + 1 < len(s) and rnums[s[i]] < rnums[s[i + 1]]:
            result += rnums[s[i + 1]] - rnums[s[i]]
            i += 2
        else:
            result += rnums[s[i]]
            i += 1

    return result

def validate_input(char):
    return char.upper() in 'IVXLCDM' or char == ''

def convert():
    roman_numeral = entry.get().upper()  # Convert input to uppercase
    try:
        result = roman_to_int(roman_numeral)
        result_label.config(text=f"Integer value: {result}")
    except:
        result_label.config(text="Invalid Roman numeral")

# Create the main window
root = tk.Tk()
root.title("Roman Numeral to Integer Converter")
root.configure(bg="#f0f0f0")

# Get screen dimensions
screen_width = root.winfo_screenwidth()
screen_height = root.winfo_screenheight()

# Set window dimensions to fullscreen
root.geometry("%dx%d+0+0" % (screen_width, screen_height))

# Create widgets
heading_label = tk.Label(root, text="Hello, This program converts Roman Numeral to Integer", font=("Arial", 14, "bold"), bg="#f0f0f0")
info_label = tk.Label(root, text="Please enter Roman Numeral in capital letters", bg="#f0f0f0")
label = tk.Label(root, text="Enter a Roman numeral:", bg="#f0f0f0")
validate_input_cmd = root.register(validate_input)
entry = tk.Entry(root, validate="key", validatecommand=(validate_input_cmd, '%S'))
convert_button = tk.Button(root, text="Convert", command=convert)
result_label = tk.Label(root, text="Integer value: ", bg="#f0f0f0")

# Place widgets in the window
heading_label.pack(pady=(20, 10))
info_label.pack()
label.pack(pady=5)
entry.pack(pady=5)
convert_button.pack(pady=5)
result_label.pack(pady=5)

# Start the GUI (Graphical User Interface)
root.mainloop()
