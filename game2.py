import tkinter as tk
import random

WIDTH = 500
HEIGHT = 700

root = tk.Tk()
root.title("Space Shooter")

canvas = tk.Canvas(root, width=WIDTH, height=HEIGHT, bg="black")
canvas.pack()

score = 0
lives = 3

score_text = canvas.create_text(
    10,10,
    text="Score: 0",
    fill="white",
    anchor="nw",
    font=("Arial",16)
)

life_text = canvas.create_text(
    390,10,
    text="Lives: 3",
    fill="white",
    anchor="nw",
    font=("Arial",16)
)

player = canvas.create_rectangle(
    220,640,280,680,
    fill="cyan"
)

bullets = []
enemies = []

LEFT=False
RIGHT=False


def press(event):
    global LEFT,RIGHT

    if event.keysym=="Left":
        LEFT=True

    if event.keysym=="Right":
        RIGHT=True

    if event.keysym=="space":
        x1,y1,x2,y2=canvas.coords(player)
        bullet=canvas.create_rectangle(
            (x1+x2)/2-3,y1-15,
            (x1+x2)/2+3,y1,
            fill="yellow"
        )
        bullets.append(bullet)


def release(event):
    global LEFT,RIGHT

    if event.keysym=="Left":
        LEFT=False

    if event.keysym=="Right":
        RIGHT=False


root.bind("<KeyPress>",press)
root.bind("<KeyRelease>",release)


def spawn_enemy():
    x=random.randint(20,460)

    enemy=canvas.create_rectangle(
        x,0,x+40,40,
        fill="red"
    )

    enemies.append(enemy)

    root.after(900,spawn_enemy)


spawn_enemy()


def game_loop():
    global score,lives

    if LEFT:
        canvas.move(player,-7,0)

    if RIGHT:
        canvas.move(player,7,0)

    x1,y1,x2,y2=canvas.coords(player)

    if x1<0:
        canvas.coords(player,0,y1,60,y2)

    if x2>WIDTH:
        canvas.coords(player,WIDTH-60,y1,WIDTH,y2)

    for bullet in bullets[:]:
        canvas.move(bullet,0,-10)

        if canvas.coords(bullet)[1]<0:
            canvas.delete(bullet)
            bullets.remove(bullet)

    for enemy in enemies[:]:
        canvas.move(enemy,0,4)

        if canvas.coords(enemy)[3]>HEIGHT:
            canvas.delete(enemy)
            enemies.remove(enemy)
            lives-=1
            canvas.itemconfig(life_text,text=f"Lives: {lives}")

        for bullet in bullets[:]:
            bx1,by1,bx2,by2=canvas.coords(bullet)
            ex1,ey1,ex2,ey2=canvas.coords(enemy)

            if bx2>ex1 and bx1<ex2 and by2>ey1 and by1<ey2:
                canvas.delete(enemy)
                canvas.delete(bullet)

                if enemy in enemies:
                    enemies.remove(enemy)

                if bullet in bullets:
                    bullets.remove(bullet)

                score+=10
                canvas.itemconfig(score_text,text=f"Score: {score}")
                break

        if enemy in enemies:
            ex1,ey1,ex2,ey2=canvas.coords(enemy)
            px1,py1,px2,py2=canvas.coords(player)

            if ex2>px1 and ex1<px2 and ey2>py1 and ey1<py2:
                canvas.create_text(
                    WIDTH//2,
                    HEIGHT//2,
                    text="GAME OVER",
                    fill="white",
                    font=("Arial",32,"bold")
                )
                return

    if lives<=0:
        canvas.create_text(
            WIDTH//2,
            HEIGHT//2,
            text="GAME OVER",
            fill="white",
            font=("Arial",32,"bold")
        )
        return

    root.after(16,game_loop)


game_loop()

root.mainloop()