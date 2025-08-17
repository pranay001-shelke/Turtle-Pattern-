import tkinter as tk
from tkinter import ttk, colorchooser, messagebox
import turtle
import colorsys
import threading
import random




def pattern_rainbow():
    screen = turtle.Screen()
    screen.clearscreen()
    screen.bgcolor(bg_color)
    t = turtle.Turtle()
    t.speed(0)
    turtle.tracer(10)

    h = 0
    for i in range(16):
        for j in range(18):
            c = colorsys.hsv_to_rgb(h, 1, 1)
            t.color(c)
            h += 0.005

            t.right(90)
            t.circle(150 - j * 6, 90)
            t.left(90)
            t.circle(150 - j * 6, 90)
            t.right(180)
            t.circle(40, 24)
    turtle.done()


def pattern_star():
    screen = turtle.Screen()
    screen.clearscreen()
    screen.bgcolor(bg_color)
    t = turtle.Turtle()
    t.speed(0)

    for i in range(72):
        t.color(random.choice(colors))
        t.forward(200)
        t.right(170)  
    turtle.done()


def pattern_spiral():
    screen = turtle.Screen()
    screen.clearscreen()
    screen.bgcolor(bg_color)
    t = turtle.Turtle()
    t.speed(0)
    colors_count = 36

    for i in range(200):
        c = colorsys.hsv_to_rgb(i / colors_count, 1, 1)
        t.color(c)
        t.circle(i, 60)
        t.left(20)
        t.circle(i, 60)
        t.left(20)
    turtle.done()



def run_in_thread(func):
    threading.Thread(target=func).start()

def choose_bg():
    global bg_color
    color_code = colorchooser.askcolor(title="Choose Background Color")
    if color_code[1]:
        bg_color = color_code[1]
        messagebox.showinfo("Background Changed", f"Background set to {bg_color}")

def exit_app():
    root.destroy()


bg_color = "black"
colors = ["red", "blue", "green", "yellow", "purple", "orange", "cyan"]


root = tk.Tk()
root.title("Big Turtle Pattern Generator")
root.geometry("400x400")
root.configure(bg="#1e1e1e")

title = tk.Label(root, text="Turtle Pattern Generator ", 
                 font=("Arial", 16, "bold"), fg="white", bg="#1e1e1e")
title.pack(pady=15)

# Pattern Buttons
btn1 = ttk.Button(root, text="Rainbow Pattern", command=lambda: run_in_thread(pattern_rainbow))
btn1.pack(pady=10)

btn2 = ttk.Button(root, text="Star Pattern", command=lambda: run_in_thread(pattern_star))
btn2.pack(pady=10)

btn3 = ttk.Button(root, text="Spiral Pattern", command=lambda: run_in_thread(pattern_spiral))
btn3.pack(pady=10)


btn_color = ttk.Button(root, text="Change Background Color", command=choose_bg)
btn_color.pack(pady=20)


btn_exit = ttk.Button(root, text="Exit", command=exit_app)
btn_exit.pack(pady=10)


root.mainloop()
