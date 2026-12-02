import tkinter as tk


class Kalkulator:
    def __init__(self, root):
        self.root = root
        self.root.title("Kalkulator")
        self.root.resizable(False, False)

        self.izraz = ""

        # Ekran
        self.ekran = tk.Entry(
            root, font=("Arial", 24), justify="right",
            bd=8, relief="sunken"
        )
        self.ekran.grid(row=0, column=0, columnspan=4, padx=10, pady=10, sticky="nsew")

        # Dugmad
        dugmad = [
            ("C", 1, 0), ("⌫", 1, 1), ("%", 1, 2), ("/", 1, 3),
            ("7", 2, 0), ("8", 2, 1), ("9", 2, 2), ("*", 2, 3),
            ("4", 3, 0), ("5", 3, 1), ("6", 3, 2), ("-", 3, 3),
            ("1", 4, 0), ("2", 4, 1), ("3", 4, 2), ("+", 4, 3),
            ("0", 5, 0), (".", 5, 1), ("=", 5, 2),
        ]

        for tekst, red, kolona in dugmad:
            span = 2 if tekst == "=" else 1
            boja = "#ff9500" if tekst in "/*-+=" else "#e0e0e0"
            dugme = tk.Button(
                root, text=tekst, font=("Arial", 18), bg=boja,
                width=5, height=2,
                command=lambda t=tekst: self.klik(t)
            )
            dugme.grid(row=red, column=kolona, columnspan=span,
                       padx=3, pady=3, sticky="nsew")

        # Podrška za tastaturu
        self.root.bind("<Key>", self.tastatura)

    def klik(self, vrednost):
        if vrednost == "C":
            self.izraz = ""
        elif vrednost == "⌫":
            self.izraz = self.izraz[:-1]
        elif vrednost == "=":
            self.izracunaj()
            return
        else:
            self.izraz += vrednost
        self.osvezi()

    def izracunaj(self):
        try:
            izraz = self.izraz.replace("%", "/100")
            rezultat = eval(izraz, {"__builtins__": {}}, {})
            # Prikaži ceo broj bez ".0"
            if isinstance(rezultat, float) and rezultat.is_integer():
                rezultat = int(rezultat)
            self.izraz = str(rezultat)
        except ZeroDivisionError:
            self.izraz = ""
            self.ekran.delete(0, tk.END)
            self.ekran.insert(0, "Deljenje nulom")
            return
        except Exception:
            self.izraz = ""
            self.ekran.delete(0, tk.END)
            self.ekran.insert(0, "Greška")
            return
        self.osvezi()

    def osvezi(self):
        self.ekran.delete(0, tk.END)
        self.ekran.insert(0, self.izraz)

    def tastatura(self, event):
        if event.char in "0123456789.+-*/%":
            self.klik(event.char)
        elif event.keysym in ("Return", "KP_Enter"):
            self.klik("=")
        elif event.keysym == "BackSpace":
            self.klik("⌫")
        elif event.keysym == "Escape":
            self.klik("C")


if __name__ == "__main__":
    root = tk.Tk()
    Kalkulator(root)
    root.mainloop()