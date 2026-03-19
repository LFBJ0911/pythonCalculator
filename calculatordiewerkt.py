#!/usr/bin/env python3

import tkinter as tk

#KLEURTJES voor de rekenmachine
zwart = "#0c0c0c"
secondary_paars = "#5e0062"
primary_roze = "#7c1d5a"
grijsblauw = "#336997"
font_roze = "#af158c"

# Global variable
expr = ""

# Functies knoppen
def press(key):
    global expr
    expr += str(key)
    display.set(expr)

def equal():
    global expr

    try:
        result = str(eval(expr))
        display.set(result)
        expr = ""
    except Exception:
        if '/0' in expr:
            display.set("Undefined: /0 in expr (press 'clear' first)")
            expr = ""
        else:
            display.set("error, (press 'clear' first)")
            expr = ""


def clear():
    global expr
    expr = ""
    display.set("")

def delete():
    global expr
    expr = expr[:-1]
    display.set(expr)


def create_button(parent, text, bg_color, fg_color, command=None):
    """Create a button with consistent styling."""
    if command is None:
        def command():
            return press(text)
    return tk.Button(parent, text=text, background=bg_color, foreground=fg_color,
                     font="Ubuntu 20 bold", command=command)

# Main Program:

if __name__ == "__main__":

    # Window
    mother = tk.Tk()
    mother.geometry("400x400")
    mother.title("Maarten's Scientific Calculator")

    # Top Frame
    top_frame = tk.Frame(mother, background = zwart)

    # Entry Field
    display = tk.StringVar()

    entryfield_label = tk.Entry(top_frame, background = secondary_paars, foreground = zwart, font = "Ubuntu 20",
                                borderwidth = 10, relief = "sunken", textvariable = display)

    # Knoppen Frame
    bottom_frame = tk.Frame(mother, background = zwart)

    knoppen_cijfers = {}
    for i in range(10):
        knoppen_cijfers[i] = create_button(bottom_frame, str(i), primary_roze, grijsblauw)

    operators = {
        "decimaal": ".",
        "delen": "/",
        "haakjes_open": "(",
        "haakjes_sluiten": ")",
        "min": "-",
        "plus": "+",
        "vermenigvuldigen": "*"
    }

    knoppen_operators = {}
    for name, symbol in operators.items():
        knoppen_operators[name] = create_button(bottom_frame, symbol, secondary_paars, font_roze)

    knop_clear = create_button(bottom_frame, "clear", grijsblauw, zwart, clear)
    knop_delete = create_button(bottom_frame, "del", grijsblauw, zwart, delete)
    knop_enter = create_button(bottom_frame, "enter", secondary_paars, font_roze, equal)
    knop_macht = create_button(bottom_frame, "^", secondary_paars, font_roze, lambda: press("**"))

    # Knoppen Frame Layout

    for col in range(4):
        bottom_frame.columnconfigure(col, weight=1, uniform='fred')

    for row in range(6):
        bottom_frame.rowconfigure(row, weight=1, uniform='fred')

    # Layout van de knoppen

    grid_options = {'sticky': 'nsew', 'pady': 5, 'padx': 5}

    knoppen_cijfers[0].grid(row=5, column=0, columnspan=2, **grid_options)
    knoppen_cijfers[1].grid(row=4, column=0, **grid_options)
    knoppen_cijfers[2].grid(row=4, column=1, **grid_options)
    knoppen_cijfers[3].grid(row=4, column=2, **grid_options)
    knoppen_cijfers[4].grid(row=3, column=0, **grid_options)
    knoppen_cijfers[5].grid(row=3, column=1, **grid_options)
    knoppen_cijfers[6].grid(row=3, column=2, **grid_options)
    knoppen_cijfers[7].grid(row=2, column=0, **grid_options)
    knoppen_cijfers[8].grid(row=2, column=1, **grid_options)
    knoppen_cijfers[9].grid(row=2, column=2, **grid_options)

    knoppen_operators["decimaal"].grid(row=5, column=2, **grid_options)
    knoppen_operators["delen"].grid(row=1, column=1, **grid_options)
    knoppen_operators["haakjes_open"].grid(row=0, column=0, **grid_options)
    knoppen_operators["haakjes_sluiten"].grid(row=0, column=1, **grid_options)
    knoppen_operators["min"].grid(row=1, column=3, **grid_options)
    knoppen_operators["plus"].grid(row=2, column=3, rowspan=2, **grid_options)
    knoppen_operators["vermenigvuldigen"].grid(row=1, column=2, **grid_options)

    knop_macht.grid(row=1, column=0, **grid_options)
    knop_clear.grid(row=0, column=3, **grid_options)
    knop_delete.grid(row=0, column=2, **grid_options)
    knop_enter.grid(row=4, column=3, rowspan=2, **grid_options)

    '''
    #Scientific Menu Frame
    wetenschappelijk_frame = tk.Frame(master = )

    # Wetenschappelijke Knoppen:
    knop_pi = tk.Button(wetenschappelijk_frame, text = "\u03C0")
    knop_e = tk.Button(wetenschappelijk_frame, text = "e")
    knop_log = tk.Button(wetenschappelijk_frame, text = "log")
    knop_ln = tk.Button(wetenschappelijk_frame, text = "ln")
    knop_fac = tk.Button(wetenschappelijk_frame, text = "x!")

    knop_mean = tk.Button(wetenschappelijk_frame, text = "mean(x)")
    knop_sinus = tk.Button(wetenschappelijk_frame, text = "sin")
    knop_cosinus = tk.Button(wetenschappelijk_frame, text = "cos")
    knop_tangens = tk.Button(wetenschappelijk_frame, text = "tan")
    knop_negatief = tk.Button(wetenschappelijk_frame, text = "(-)")

    knop_pro1000 = tk.Button(wetenschappelijk_frame, text = "\u2030")
    knop_arcsinus = tk.Button(wetenschappelijk_frame, text = "sin-1")
    knop_arccos = tk.Button(wetenschappelijk_frame, text = "cos-1")
    knop_arctan = tk.Button(wetenschappelijk_frame, text = "tan-1")
    knop_pro100 = tk.Button(wetenschappelijk_frame, text = "%")

    knop_exp = tk.Button(wetenschappelijk_frame, text = "*10^x")
    knop_tot_de_macht = tk.Button(wetenschappelijk_frame, text = "x^y")
 
    knop_wortel = tk.Button(wetenschappelijk_frame, text = "\u221A")
    '''

    # Mother Layout
    entryfield_label.pack(side = "top", expand = False, fill = "x")
    top_frame.pack(side = "top", expand = False, fill = "both")
    bottom_frame.pack(side = "top", expand = True, fill = "both")

    # RUN
    mother.mainloop()

