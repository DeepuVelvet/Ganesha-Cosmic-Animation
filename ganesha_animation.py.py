import tkinter as tk
import random
import math

# ==========================================
# 🕉️ LORD GANESHA COSMIC ANIMATION
# ==========================================

WIDTH = 1000
HEIGHT = 700

CX = WIDTH // 2
CY = HEIGHT // 2

root = tk.Tk()
root.title("🕉️ Ganesha Cosmic Galaxy")
root.geometry(f"{WIDTH}x{HEIGHT}")
root.configure(bg="black")

canvas = tk.Canvas(
    root,
    width=WIDTH,
    height=HEIGHT,
    bg="black",
    highlightthickness=0
)

canvas.pack()

# ==========================================
# ⭐ BACKGROUND STARS
# ==========================================

stars = []

for i in range(250):

    x = random.randint(0, WIDTH)
    y = random.randint(0, HEIGHT)

    size = random.choice([1, 1, 1, 2, 2, 3])

    star = canvas.create_oval(
        x - size,
        y - size,
        x + size,
        y + size,
        fill=random.choice([
            "white",
            "#FFD580",
            "#FFB347",
            "#FFE4A3"
        ]),
        outline=""
    )

    stars.append({
        "id": star,
        "phase": random.random() * 10
    })


# ==========================================
# 🌌 GALAXY PARTICLES
# ==========================================

particles = []

COLORS = [
    "#FF6B00",
    "#FF8C00",
    "#FFA500",
    "#FFD166",
    "#FFB347",
    "#FFE4A3",
    "#FFF2CC"
]

for i in range(3000):

    radius = random.uniform(90, 440)

    arm = random.randint(0, 4)

    angle = (
        radius * 0.035
        + arm * (2 * math.pi / 5)
        + random.uniform(-0.35, 0.35)
    )

    spread = random.uniform(-18, 18)

    x = radius * math.cos(angle) + spread
    y = radius * math.sin(angle) + spread

    size = random.choice([1, 1, 1, 2, 2, 3])

    particle = canvas.create_oval(
        CX + x - size,
        CY + y - size,
        CX + x + size,
        CY + y + size,
        fill=random.choice(COLORS),
        outline=""
    )

    particles.append({
        "id": particle,
        "radius": radius,
        "angle": angle,
        "spread": spread,
        "size": size
    })


# ==========================================
# 💫 GOLDEN HALO
# ==========================================

halo_layers = [
    (180, "#160900"),
    (160, "#291000"),
    (140, "#3D1800"),
    (120, "#552300"),
    (100, "#733200"),
    (80, "#994400"),
    (60, "#C65A00"),
    (40, "#E88900")
]

for size, color in halo_layers:

    canvas.create_oval(
        CX - size,
        CY - size,
        CX + size,
        CY + size,
        fill=color,
        outline=""
    )


# ==========================================
# 🕉️ GANESHA
# ==========================================

ganesha = tk.Canvas(
    root,
    width=1,
    height=1
)

# ------------------------------------------
# 👑 CROWN
# ------------------------------------------

canvas.create_polygon(
    CX - 45, CY - 120,
    CX - 25, CY - 155,
    CX,      CY - 125,
    CX + 25, CY - 155,
    CX + 45, CY - 120,
    CX + 35, CY - 95,
    CX - 35, CY - 95,
    fill="#FFD26B",
    outline=""
)

# Crown jewel

canvas.create_oval(
    CX - 8,
    CY - 140,
    CX + 8,
    CY - 124,
    fill="#FFF3B0",
    outline=""
)


# ------------------------------------------
# 🐘 HEAD
# ------------------------------------------

canvas.create_oval(
    CX - 70,
    CY - 90,
    CX + 70,
    CY + 55,
    fill="#E8894A",
    outline=""
)


# ------------------------------------------
# 👂 LEFT EAR
# ------------------------------------------

canvas.create_oval(
    CX - 105,
    CY - 65,
    CX - 35,
    CY + 35,
    fill="#D66F38",
    outline=""
)


# ------------------------------------------
# 👂 RIGHT EAR
# ------------------------------------------

canvas.create_oval(
    CX + 35,
    CY - 65,
    CX + 105,
    CY + 35,
    fill="#D66F38",
    outline=""
)


# ------------------------------------------
# 👁️ EYES
# ------------------------------------------

canvas.create_oval(
    CX - 42,
    CY - 25,
    CX - 25,
    CY - 8,
    fill="black",
    outline=""
)

canvas.create_oval(
    CX + 25,
    CY - 25,
    CX + 42,
    CY - 8,
    fill="black",
    outline=""
)


# ==========================================
# 🐘 TRUNK
# ==========================================

canvas.create_line(
    CX,
    CY - 5,
    CX,
    CY + 50,
    CX - 12,
    CY + 78,
    CX - 35,
    CY + 78,
    fill="#E8894A",
    width=22,
    smooth=True
)


# ==========================================
# 🦷 TUSKS
# ==========================================

canvas.create_polygon(
    CX - 30, CY + 25,
    CX - 55, CY + 45,
    CX - 25, CY + 40,
    fill="#FFF1C1",
    outline=""
)

canvas.create_polygon(
    CX + 30, CY + 25,
    CX + 55, CY + 45,
    CX + 25, CY + 40,
    fill="#FFF1C1",
    outline=""
)


# ==========================================
# 🕉️ BODY
# ==========================================

canvas.create_oval(
    CX - 80,
    CY + 35,
    CX + 80,
    CY + 180,
    fill="#C65A32",
    outline=""
)


# ==========================================
# 🪷 ARMS
# ==========================================

canvas.create_line(
    CX - 55,
    CY + 80,
    CX - 120,
    CY + 120,
    fill="#D66F38",
    width=20
)

canvas.create_line(
    CX + 55,
    CY + 80,
    CX + 120,
    CY + 120,
    fill="#D66F38",
    width=20
)


# ==========================================
# ✨ FOREHEAD SYMBOL
# ==========================================

canvas.create_text(
    CX,
    CY - 50,
    text="ॐ",
    fill="#FFD166",
    font=("Arial", 24, "bold")
)





# ==========================================
# ✨ SMALL SPARKLES
# ==========================================

sparkles = []

for i in range(35):

    x = random.randint(100, WIDTH - 100)
    y = random.randint(70, HEIGHT - 70)

    sparkle = canvas.create_text(
        x,
        y,
        text="✦",
        fill=random.choice([
            "#FFD166",
            "#FFF2CC",
            "#FFB347"
        ]),
        font=("Arial", random.randint(8, 16))
    )

    sparkles.append({
        "id": sparkle,
        "phase": random.random() * 10
    })
 

rotation = 0


def animate():

    global rotation

    # 🌌 Rotate the galaxy
    rotation += 0.08

    # ======================================
    # 🌀 MOVE GALAXY PARTICLES
    # ======================================

    for p in particles:

        # Current angle + rotation
        angle = p["angle"] + rotation

        radius = p["radius"]

        # Calculate new position
        x = radius * math.cos(angle)
        y = radius * math.sin(angle)

        # Add a little spread
        x += p["spread"] * math.cos(angle + math.pi / 2)
        y += p["spread"] * math.sin(angle + math.pi / 2)

        size = p["size"]

        # Move particle
        canvas.coords(
            p["id"],
            CX + x - size,
            CY + y - size,
            CX + x + size,
            CY + y + size
        )

    # ======================================
    # ⭐ TWINKLING STARS
    # ======================================

    for star in stars:

        star["phase"] += 0.15

        brightness = (
            math.sin(star["phase"]) + 1
        ) / 2

        size = 1 + int(brightness * 2)

        coords = canvas.coords(star["id"])

        if coords:

            x = (coords[0] + coords[2]) / 2
            y = (coords[1] + coords[3]) / 2

            canvas.coords(
                star["id"],
                x - size,
                y - size,
                x + size,
                y + size
            )

    # ======================================
    # ✨ SPARKLES
    # ======================================

    for sparkle in sparkles:

        sparkle["phase"] += 0.15

        brightness = (
            math.sin(sparkle["phase"]) + 1
        ) / 2

        if brightness > 0.6:

            canvas.itemconfig(
                sparkle["id"],
                fill="#FFF2CC"
            )

        else:

            canvas.itemconfig(
                sparkle["id"],
                fill="#FFB347"
            )

    # ======================================
    # 🔄 RUN AGAIN
    # ======================================

    root.after(20, animate)

    # --------------------------------------
    # 🌌 Rotate galaxy
    # --------------------------------------

    for p in particles:

        angle = p["angle"] + rotation

        radius = p["radius"]

        x = (
            radius * math.cos(angle)
            + p["spread"] * math.cos(angle + math.pi / 2)
        )

        y = (
            radius * math.sin(angle)
            + p["spread"] * math.sin(angle + math.pi / 2)
        )

        size = p["size"]

        canvas.coords(
            p["id"],
            CX + x - size,
            CY + y - size,
            CX + x + size,
            CY + y + size
        )

    # --------------------------------------
    # ⭐ Twinkle stars
    # --------------------------------------

    for star in stars:

        star["phase"] += 0.015

        brightness = (
            math.sin(star["phase"]) + 1
        ) / 2

        size = 1 + int(brightness * 2)

        coords = canvas.coords(star["id"])

        if coords:
            x = (coords[0] + coords[2]) / 2
            y = (coords[1] + coords[3]) / 2

            canvas.coords(
                star["id"],
                x - size,
                y - size,
                x + size,
                y + size
            )

# ==========================================
# 🪷 LOTUS BASE
# ==========================================

for offset in [-60, -30, 0, 30, 60]:

    canvas.create_oval(
        CX + offset - 35,
        CY + 165,
        CX + offset + 35,
        CY + 205,
        fill="#E66A8A",
        outline=""
    )


    # --------------------------------------
    # ✨ Sparkles pulse
    # --------------------------------------

    for sparkle in sparkles:

        sparkle["phase"] += 0.1

        brightness = (
            math.sin(sparkle["phase"]) + 1
        ) / 2

        if brightness > 0.65:
            canvas.itemconfig(
                sparkle["id"],
                fill="#FFF2CC"
            )
        else:
            canvas.itemconfig(
                sparkle["id"],
                fill="#FFB347"
            )

    root.after(20, animate)


# ==========================================
# 🚀 START
# ==========================================

animate()

root.mainloop()