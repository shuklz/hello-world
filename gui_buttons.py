import tkinter as tk

def button_click(button_name):
    print(f"Button {button_name} clicked!")

# Create main window
root = tk.Tk()
root.title("Button GUI")
root.geometry("300x200")

# Create four buttons
button_a = tk.Button(root, text="A", command=lambda: button_click("A"), width=10, height=2)
button_a.pack(pady=5)

button_b = tk.Button(root, text="B", command=lambda: button_click("B"), width=10, height=2)
button_b.pack(pady=5)

button_c = tk.Button(root, text="C", command=lambda: button_click("C"), width=10, height=2)
button_c.pack(pady=5)

button_d = tk.Button(root, text="D", command=lambda: button_click("D"), width=10, height=2)
button_d.pack(pady=5)

# Run the application
root.mainloop()
