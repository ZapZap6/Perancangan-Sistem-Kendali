import tkinter as tk

from gui import ControlSystemApp


def main():
    root = tk.Tk()
    app = ControlSystemApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
