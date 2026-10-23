from turtle import *

screensize(10_000,10_000)
tracer(0)
m=10

lt(90)
for i in range(2):
    fd(20*m)
    lt(270)
    fd(12*m)
    rt(90)
up()
fd(9*m)
rt(90)
fd(7)
rt(90)
down()
for i in range(2):
    fd(13*m)
    rt(90)
    fd(6*m)
    rt(90)

for x in range(-5,13):
    for y in range(-10,10):
        teleport(x*m, y*m)
        dot(3,'red')


print(14*7+21*13-10*2)
update()
done()