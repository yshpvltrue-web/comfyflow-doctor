"""Local desktop interface for ComfyFlow Doctor."""
import json
import tkinter as tk
from tkinter import filedialog, messagebox
from pathlib import Path
from doctor import inspect
from inventory import check_inventory
from editor import inspect_editor

def main():
    root = tk.Tk()
    root.title("ComfyFlow Doctor")
    root.geometry("760x480")
    workflow = tk.StringVar()
    metadata = tk.StringVar()
    def choose(var):
        path = filedialog.askopenfilename(filetypes=[("JSON", "*.json"), ("All files", "*")])
        if path:
            var.set(path)
    for label, var in (("Workflow", workflow), ("Object info (optional)", metadata)):
        row = tk.Frame(root)
        row.pack(fill="x", padx=12, pady=6)
        tk.Label(row, text=label, width=22, anchor="w").pack(side="left")
        tk.Entry(row, textvariable=var).pack(side="left", fill="x", expand=True)
        tk.Button(row, text="Browse", command=lambda v=var: choose(v)).pack(side="right")
    output = tk.Text(root, wrap="word")
    def run():
        try:
            data = json.loads(Path(workflow.get()).read_text(encoding="utf-8"))
            if isinstance(data, dict) and "nodes" in data:
                issues = inspect_editor(data)
                if metadata.get():
                    issues.append("Inventory checks require API-format export.")
            else:
                issues = inspect(data)
                if metadata.get() and isinstance(data, dict):
                    issues += check_inventory(data, json.loads(Path(metadata.get()).read_text(encoding="utf-8")))
            output.delete("1.0", "end")
            output.insert("end", "\n".join(issues) or "No supported issues detected.")
        except (OSError, ValueError, TypeError, AttributeError) as exc:
            messagebox.showerror("Invalid input", str(exc))
    tk.Button(root, text="Check workflow", command=run).pack(pady=8)
    output.pack(fill="both", expand=True, padx=12, pady=12)
    root.mainloop()

if __name__ == "__main__":
    main()
