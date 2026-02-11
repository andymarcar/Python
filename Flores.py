import turtle
import time

# Configuración inicial
screen = turtle.Screen()
screen.title("Flores para María José")
t = turtle.Turtle()
t.speed(0)  # Máxima velocidad

def escribir_mensaje():
    t.penup()
    t.goto(0, 260)
    t.color("pink")
    t.write("María José", align="center", font=("Arial", 24, "normal"))
    t.goto(0, 220)
    t.color("hot pink")
    t.write("¡Te Amo!", align="center", font=("Arial", 28, "normal"))

def dibujar_petalo(tamano):
    t.circle(tamano, 60)
    t.left(120)
    t.circle(tamano, 60)
    t.left(120)

def dibujar_flor(tamano=100):
    t.fillcolor("yellow")
    for _ in range(8):  # 8 pétalos
        t.begin_fill()
        dibujar_petalo(tamano)
        t.end_fill()
        t.left(45)
    
    # Centro de la flor
    t.penup()
    t.goto(t.xcor(), t.ycor() + tamano/10)
    t.pendown()
    t.color("orange")
    t.begin_fill()
    t.circle(tamano * 0.2)
    t.end_fill()

def dibujar_tallo(longitud):
    t.setheading(270)  # Apuntar hacia abajo
    t.color("green")
    t.pensize(4)
    t.forward(longitud)

def dibujar_ramo():
    escribir_mensaje()
    
    # Flor grande en el centro
    t.penup()
    t.goto(0, 50)
    t.pendown()
    dibujar_flor(40)  # Flor grande
    t.penup()
    t.goto(0, 50)
    t.pendown()
    dibujar_tallo(160)
    
    # Flores pequeñas alrededor
    posiciones = [(-80, 0), (80, 0), (-40, -30), (40, -30)]
    for x, y in posiciones:
        t.penup()
        t.goto(x, y)
        t.pendown()
        dibujar_flor(15)  # Flores pequeñas
        t.penup()
        t.goto(x, y)
        t.pendown()
        dibujar_tallo(80)

# Dibujar el ramo
dibujar_ramo()

# Ocultar el cursor de la tortuga y mantener la ventana abierta
t.hideturtle()
screen.mainloop()

# Ocultar el cursor de la tortuga y mantener la ventana abierta
t.hideturtle()
screen.mainloop()