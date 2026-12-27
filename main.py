"""Ponto de entrada da aplicação StructureFrame."""
import os
from tkinter import Tk
from interface import FrameStructure

if __name__ == "__main__":
    root = Tk()
    height, width = root.winfo_screenheight(), root.winfo_screenwidth()
    root.title("StressFrame")
    root.geometry(f"1280x760+{max(0, width//12)}+25")
    root.resizable(False, False)
    root.minsize(1120, 680)
    try:
        root.state("zoomed")
    except Exception:
        pass  # Alguns gerenciadores de janela não implementam o estado zoomed.
    icon = os.path.join(os.path.dirname(__file__), "assets", "icon", "icon_frame.ico")
    if os.path.exists(icon):
        try:
            root.iconbitmap(icon)
        except Exception:
            pass
    app = FrameStructure(root)
    root.protocol("WM_DELETE_WINDOW", app.fechar_com_seguranca)
    root.mainloop()