import tkinter as tk
from tkinter import ttk, messagebox
from fixed_framing import fixed_framing
from variable_framing import variable_framing
from character_stuffing import character_stuffing
from bit_stuffing import bit_stuffing

def process_input():
    selected_method = method_var.get()
    user_input = input_entry.get()
    extra_input = extra_entry.get()
    
    if not user_input:
        messagebox.showerror("Error", "Please provide the input message.")
        return

    if selected_method == "Fixed Framing":
        try:
            frame_length = int(extra_input)
            output = fixed_framing(user_input, frame_length)
        except ValueError:
            messagebox.showerror("Error", "Frame length must be an integer.")
            return
    elif selected_method == "Variable Framing":
        try:
            frame_lengths = list(map(int, extra_input.split()))
            output = variable_framing(user_input, frame_lengths)
        except ValueError:
            messagebox.showerror("Error", "Frame lengths must be integers separated by spaces.")
            return
    elif selected_method == "Character Stuffing":
        output = character_stuffing(user_input)
    elif selected_method == "Bit Stuffing":
        output = bit_stuffing(user_input)
    else:
        messagebox.showerror("Error", "Invalid method selected.")
        return

    output_label.config(text=f"Output: {output}")

def reset_fields():
    method_var.set(methods[0])  # Reset dropdown to the first option
    input_entry.delete(0, tk.END)  # Clear the input field
    extra_entry.delete(0, tk.END)  # Clear the additional input field
    output_label.config(text="Output: ")  # Reset the output label

# GUI setup
root = tk.Tk()
root.title("Data Encoding Methods")
root.iconbitmap("icon.ico")  # Optional: Set an icon for the window
method_var = tk.StringVar()
methods = ["Fixed Framing", "Variable Framing", "Character Stuffing", "Bit Stuffing"]

tk.Label(root, text="Select Method:").grid(row=0, column=0, padx=10, pady=10)
method_menu = ttk.Combobox(root, textvariable=method_var, values=methods, state="readonly")
method_menu.grid(row=0, column=1, padx=10, pady=10)
method_menu.current(0)

tk.Label(root, text="Input Message:").grid(row=1, column=0, padx=10, pady=10)
input_entry = tk.Entry(root, width=50)
input_entry.grid(row=1, column=1, padx=10, pady=10)

tk.Label(root, text="Additional Input:").grid(row=2, column=0, padx=10, pady=10)
extra_entry = tk.Entry(root, width=50)
extra_entry.grid(row=2, column=1, padx=10, pady=10)

process_button = tk.Button(root, text="Process", command=process_input)
process_button.grid(row=3, column=0, pady=10)

reset_button = tk.Button(root, text="Reset", command=reset_fields)
reset_button.grid(row=3, column=1, pady=10)

output_label = tk.Label(root, text="Output: ", wraplength=400, justify="left")
output_label.grid(row=4, column=0, columnspan=2, padx=10, pady=10)

root.mainloop()
