import tkinter as tk
window = tk.Tk()
window.title("Adventuure Game")
window.geometry("1000x600")
window.configure(bg="black")
window.attributes("-fullscreen", True)
window.bind("<Escape>",lambda event: window.destroy)
window.mainloop()