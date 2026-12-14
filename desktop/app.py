"""Trusted local ABI demo; no installer or automatic loading."""
import sys
import tkinter as tk
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"bindings/python"))
from crypg import Wrapper

def main():
    if len(sys.argv)!=2: raise SystemExit("usage: python desktop/app.py /absolute/trusted/library")
    w=Wrapper(sys.argv[1])
    root=tk.Tk()
    root.title("CryPG Wrapper — local ABI")
    a,b=tk.StringVar(value="20"),tk.StringVar(value="22")
    result=tk.StringVar(value="Ready")
    for label,variable in [("A",a),("B",b)]:
        tk.Label(root,text=label).pack()
        tk.Entry(root,textvariable=variable).pack()
    def calculate():
        try: result.set(str(w.add(int(a.get()),int(b.get()))))
        except (ValueError,OverflowError): result.set("Invalid input or overflow")
    tk.Button(root,text="Add",command=calculate).pack()
    tk.Label(root,textvariable=result).pack()
    root.mainloop()
if __name__=="__main__": main()
