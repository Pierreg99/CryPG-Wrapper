"""Trusted local ABI demo; explicit library path; no installer or automatic loading."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"bindings/python"))
from crypg import Wrapper

def compute(w,a,b):
    try:
        if len(a)>12 or len(b)>12:raise ValueError("input length")
        return str(w.add(int(a),int(b)))
    except (ValueError,OverflowError):return "Invalid input or overflow"

def self_test(w):
    for a,b,expected in [("20","22","42"),("-42","2","-40"),("2147483647","1","Invalid input or overflow"),("abc","1","Invalid input or overflow")]:
        if compute(w,a,b)!=expected:raise AssertionError("Desktop ABI test failed")
    print("Desktop bundled native ABI self-test passed")

def main():
    if len(sys.argv) not in (2,3) or (len(sys.argv)==3 and sys.argv[2] not in ("--self-test","--ui-smoke")):
        raise SystemExit("usage: python desktop/app.py /absolute/trusted/library [--self-test|--ui-smoke]")
    w=Wrapper(sys.argv[1])
    mode=sys.argv[2] if len(sys.argv)==3 else None
    if mode=="--self-test":self_test(w);return
    import tkinter as tk
    root=tk.Tk()
    try:
        root.title("CryPG Wrapper — local ABI")
        a,b=tk.StringVar(value="20"),tk.StringVar(value="22")
        result=tk.StringVar(value="Ready")
        for label,variable in [("A",a),("B",b)]:
            tk.Label(root,text=label).pack()
            tk.Entry(root,textvariable=variable).pack()
        def calculate():result.set(compute(w,a.get(),b.get()))
        button=tk.Button(root,text="Add",command=calculate);button.pack()
        tk.Label(root,textvariable=result).pack()
        if mode=="--ui-smoke":
            root.update()
            button.invoke();root.update_idletasks()
            if result.get()!="42":raise AssertionError("UI result")
            a.set("2147483647");b.set("1");button.invoke()
            if result.get()!="Invalid input or overflow":raise AssertionError("UI overflow")
            print("Desktop Tk widget interaction smoke passed")
        else:root.mainloop()
    finally:root.destroy()
if __name__=="__main__":main()
