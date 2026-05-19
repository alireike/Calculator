import tkinter as tk
from tkinter import font


class Calculator(tk.Tk):
    def __init__(self) -> None:
        super().__init__()
        self.title("Calculator")
        self.geometry("320x440")
        self.resizable(False, False)
        self.configure(bg="#1e1e1e")

        self.expression = ""
        self.display_var = tk.StringVar(value="0")
        self.just_evaluated = False

        self._build_display()
        self._build_buttons()
        self._bind_keys()

    def _build_display(self) -> None:
        display_font = font.Font(family="Segoe UI", size=28, weight="bold")
        display = tk.Label(
            self,
            textvariable=self.display_var,
            anchor="e",
            bg="#1e1e1e",
            fg="#ffffff",
            font=display_font,
            padx=16,
            pady=24,
        )
        display.pack(fill="both")

    def _build_buttons(self) -> None:
        layout = [
            ["C", "(", ")", "/"],
            ["7", "8", "9", "*"],
            ["4", "5", "6", "-"],
            ["1", "2", "3", "+"],
            ["+/-", "0", ".", "="],
        ]
        frame = tk.Frame(self, bg="#1e1e1e")
        frame.pack(expand=True, fill="both", padx=8, pady=8)

        btn_font = font.Font(family="Segoe UI", size=16, weight="bold")
        for r, row in enumerate(layout):
            frame.rowconfigure(r, weight=1)
            for c, label in enumerate(row):
                frame.columnconfigure(c, weight=1)
                bg, fg = self._button_colors(label)
                btn = tk.Button(
                    frame,
                    text=label,
                    font=btn_font,
                    bg=bg,
                    fg=fg,
                    activebackground=bg,
                    activeforeground=fg,
                    relief="flat",
                    bd=0,
                    command=lambda t=label: self.on_press(t),
                )
                btn.grid(row=r, column=c, sticky="nsew", padx=4, pady=4)

    @staticmethod
    def _button_colors(label: str) -> tuple[str, str]:
        if label == "=":
            return "#ff9500", "#ffffff"
        if label in {"/", "*", "-", "+", "(", ")"}:
            return "#3a3a3c", "#ff9500"
        if label in {"C", "+/-"}:
            return "#a5a5a5", "#000000"
        return "#505050", "#ffffff"

    def _bind_keys(self) -> None:
        for ch in "0123456789.+-*/()":
            self.bind(ch, lambda e, c=ch: self.on_press(c))
        self.bind("<Return>", lambda e: self.on_press("="))
        self.bind("<KP_Enter>", lambda e: self.on_press("="))
        self.bind("<Escape>", lambda e: self.on_press("C"))
        self.bind("<BackSpace>", lambda e: self._backspace())

    def _backspace(self) -> None:
        if self.just_evaluated:
            self.expression = ""
            self.just_evaluated = False
        self.expression = self.expression[:-1]
        self.display_var.set(self.expression or "0")

    def on_press(self, key: str) -> None:
        if key == "C":
            self.expression = ""
            self.display_var.set("0")
            self.just_evaluated = False
            return

        if key == "=":
            self._evaluate()
            return

        if key == "+/-":
            self._toggle_sign()
            return

        if self.just_evaluated and key.isdigit():
            self.expression = ""
        self.just_evaluated = False

        self.expression += key
        self.display_var.set(self.expression)

    def _toggle_sign(self) -> None:
        if not self.expression:
            return
        if self.expression.startswith("-"):
            self.expression = self.expression[1:]
        else:
            self.expression = "-" + self.expression
        self.display_var.set(self.expression)

    def _evaluate(self) -> None:
        if not self.expression:
            return
        try:
            result = eval(self.expression, {"__builtins__": {}}, {})
        except ZeroDivisionError:
            self.display_var.set("Error: /0")
            self.expression = ""
            self.just_evaluated = True
            return
        except Exception:
            self.display_var.set("Error")
            self.expression = ""
            self.just_evaluated = True
            return

        if isinstance(result, float) and result.is_integer():
            result = int(result)
        text = str(result)
        self.display_var.set(text)
        self.expression = text
        self.just_evaluated = True


if __name__ == "__main__":
    Calculator().mainloop()
