import turtle                 
turtle.setup(1000, 600)       
turtle.bgcolor("skyblue")    
t = turtle.Turtle()
t.speed(0)                    


def rect(x, y, width, height, color):
    t.penup()
    t.goto(x, y)
    t.pendown()
    t.fillcolor(color)
    t.begin_fill()
    t.goto(x + width, y)
    t.goto(x + width, y + height)
    t.goto(x, y + height)
    t.goto(x, y)
    t.end_fill()


def triangle(x, y, width, height, color):
    t.penup()
    t.goto(x, y)
    t.pendown()
    t.fillcolor(color)
    t.begin_fill()
    t.goto(x + width, y)
    t.goto(x + width / 2, y + height)
    t.goto(x, y)
    t.end_fill()


def house(x, y, wall, roof):
    rect(x, y, 100, 100, wall)         
    triangle(x - 10, y + 100, 120, 70, roof)  
    rect(x + 12, y + 50, 30, 30, "white")   
    rect(x + 58, y, 28, 55, "brown")        


def tree(x, y, color):
    rect(x + 30, y, 20, 50, "brown")        
    triangle(x, y + 50, 80, 80, color)      
    triangle(x + 10, y + 95, 60, 70, color)


rect(-500, -300, 1000, 220, "lightgreen")   
rect(-500, -230, 1000, 110, "gray")      


t.penup()
t.goto(-400, 220)
t.dot(80, "yellow")


tree(-480, -80, "green")
house(-380, -80, "white", "orange")
house(-240, -80, "pink", "blue")
house(-100, -80, "lightyellow", "red")
tree(20, -80, "limegreen")


rect(120, -80, 75, 130, "plum")
rect(210, -80, 75, 200, "orchid")
rect(300, -80, 75, 270, "purple")
tree(395, -80, "green")


rect(-250, -190, 140, 40, "navy")    
rect(-215, -150, 70, 30, "lightblue")    
t.penup()
t.goto(-220, -190)
t.dot(32, "black")           
t.goto(-140, -190)
t.dot(32, "black")                      


t.hideturtle()                             
turtle.done()                               

