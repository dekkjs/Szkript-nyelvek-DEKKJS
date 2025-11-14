import tkinter as tk
from app import KBApp


def main():
    root = tk.Tk()
    app = KBApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
