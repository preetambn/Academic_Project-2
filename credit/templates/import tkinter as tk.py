import tkinter as tk
def draw_square():
    Canvas.create_square(100,100,100,100,fill="red")
def draw_circle():
    Canvas.create_oval(400,400,500,500,fill="blue")
def draw_triangle():
    Canvas.create_polygon(250,250,300,250,350,350,fill="green")
def draw_rectangle():
    Canvas.create_rectangle(400,100,500,300,fill="orange")
def clear_canvas():
    Canvas.delete("all")
root=tk.Tk()
root.title("Shpaes and GUI controls :")
Canvas=tk.Canvas(root,width=800,height=500)
Canvas.pack()
square_button=tk.Button(root,text="Draw Square",command=draw_square)
square_button.pack()
circle_button=tk.Button(root,text="Draw Circle",command=draw_circle)
circle_button.pack()
triangle_button=tk.Button(root,text="Draw Triangle",command=draw_triangle)
triangle_button.pack()
rectangle_button=tk.Button(root,text="Draw Rectangle",command=draw_rectangle)
rectangle_button.pack()
clear_button=tk.Button(root,text="Clear",command=clear_canvas)
clear_button.pack()
