import tkinter as tk

class CalSiApp:
    def __init__(self, root):
        self.root = root
        self.root.title("CalSi - Simple Calculator")

        self.expression = ""

        self.entry = tk.Entry(root, width=16, font=('Arial', 24), borderwidth=2, relief='ridge', justify='right')
        self.entry.grid(row=0, column=0, columnspan=4)

        buttons = [
            '7', '8', '9', '/',
            '4', '5', '6', '*',
            '1', '2', '3', '-',
            '0', '.', '=', '+'
        ]

        row_val = 1
        col_val = 0
        for button in buttons:
            action = lambda x=button: self.on_button_click(x)
            bgc="lightgray" if button not in {'=', '/', '*', '-', '+'} else "lightblue"
            fgc="black" if button not in {'=', '/', '*', '-', '+'} else "white"
            tk.Button(root, text=button, width=4, height=2, font=('Arial', 18), command=action,bg=bgc,fg=fgc).grid(row=row_val, column=col_val)
            col_val += 1
            if col_val > 3:
                col_val = 0
                row_val += 1
        tk.Button(root, text="^", width=4, height=2, font=('Arial', 18), command=lambda: self.on_button_click("^"),bg=bgc,fg=fgc).grid(row=row_val, column=col_val)
        tk.Button(root, text="%", width=4, height=2, font=('Arial', 18), command=lambda: self.on_button_click("%"),bg=bgc,fg=fgc).grid(row=row_val, column=col_val+1)
        tk.Button(root, text="C", width=4, height=2, font=('Arial', 18), command=self.clear,bg="red",fg="white").grid(row=row_val, column=col_val+2)
        tk.Button(root, text="<", width=4, height=2, font=('Arial', 18), command=self.backspace,bg="orange",fg="white").grid(row=row_val, column=col_val+3)
    def on_button_click(self, char):
        if char == '=':
            try:
                result = str(eval(self.expression))
                self.entry.delete(0, tk.END)
                self.entry.insert(tk.END, result)
                self.expression = result
            except Exception as e:
                self.entry.delete(0, tk.END)
                self.entry.insert(tk.END, "Error")
                self.expression = ""
        else:
            self.expression += str(char)
            self.entry.delete(0, tk.END)
            self.entry.insert(tk.END, self.expression)

    def clear(self):
        self.expression = ""
        self.entry.delete(0, tk.END)
    def backspace(self):
        self.expression = self.expression[:-1]
        self.entry.delete(0, tk.END)
        self.entry.insert(tk.END, self.expression)

if __name__ == "__main__":
    root = tk.Tk()
    app = CalSiApp(root)
    root.mainloop()