import os, keyboard, random, time, copy

# ---------- VARIABLES GLOBALES ----------
vidas = 3
puntaje = 0
nivel_actual = 0

niveles = [
    [
        list("################"),
        list("#😋   *   *   * #"),
        list("# ### ### ###   ##"),
        list("# *   *   *   *  #"),
        list("################")
    ],
    [
        list("################"),
        list("#😋 * * ### * * #"),
        list("# ### # # ###    #"),
        list("# *   * *   *  #"),
        list("################")
    ],
    [
        list("################"),
        list("#😋1  * * * * *  #"),
        list("# #### # ####    ##"),
        list("# * *  ###  * *  #"),
        list("################")
    ]
]

# Guardamos copia original para reiniciar niveles
niveles_originales = copy.deepcopy(niveles)

# Posiciones iniciales
pos_pacman = [1, 1]
pos_fantasma = [3, 8]


# ---------- FUNCIONES PRINCIPALES ----------

def imprimir():
    os.system("cls")
    print(f"Vidas: {vidas}   Puntos: {puntaje}   Nivel: {nivel_actual+1}")
    for fila in niveles[nivel_actual]:
        print("".join(fila))
    print("\nUsa flechas para moverte. Q para salir.")


def mover_pacman(dx, dy):
    global pos_pacman, puntaje, nivel_actual, vidas

    x, y = pos_pacman
    nx, ny = x + dx, y + dy

    # Si choca con muro
    if niveles[nivel_actual][nx][ny] == "#":
        return

    # Si come galleta
    if niveles[nivel_actual][nx][ny] == "*":
        puntaje += 10

    # Mover Pacman
    niveles[nivel_actual][x][y] = " "
    niveles[nivel_actual][nx][ny] = "😋"
    pos_pacman = [nx, ny]

    # Mover fantasma
    mover_fantasma()

    # Ver colisión
    if pos_pacman == pos_fantasma:
        vidas -= 1
        print("💀 El fantasma te atrapó 💀")
        time.sleep(1)
        if vidas == 0:
            print("\nGAME OVER 💀")
            input("Presiona ENTER para volver al menú...")
            reiniciar_todo()
            return
        reiniciar_nivel()

    # Ver si completó nivel
    if not any("*" in fila for fila in niveles[nivel_actual]):
        nivel_actual += 1
        if nivel_actual >= len(niveles):
            print("\n🎉 ¡GANASTE TODOS LOS NIVELES! 🎉")
            input("Presiona ENTER para volver al menú...")
            reiniciar_todo()
            return
        print("\n⭐ Nivel completado ⭐")
        time.sleep(1)
        reiniciar_nivel()

    imprimir()


def mover_fantasma():
    global pos_fantasma

    x, y = pos_fantasma
    niveles[nivel_actual][x][y] = " "

    px, py = pos_pacman
    distancia = abs(px - x) + abs(py - y)

    # A veces el fantasma "se confunde" o reacciona tarde
    prob_error = 0.4  # 30% del tiempo se mueve al azar
    perseguir = random.random() > prob_error

    if perseguir and distancia <= 6:  # solo persigue si está cerca
        opciones = []
        if px < x: opciones.append((-1, 0))
        if px > x: opciones.append((1, 0))
        if py < y: opciones.append((0, -1))
        if py > y: opciones.append((0, 1))
    else:
        # Movimiento aleatorio para despistar
        opciones = [(0,1),(0,-1),(1,0),(-1,0)]

    random.shuffle(opciones)
    for dx, dy in opciones:
        nx, ny = x + dx, y + dy
        if niveles[nivel_actual][nx][ny] != "#":
            pos_fantasma = [nx, ny]
            break

    fx, fy = pos_fantasma
    niveles[nivel_actual][fx][fy] = "👻"


def reiniciar_nivel():
    global niveles, pos_pacman, pos_fantasma
    niveles[nivel_actual] = [list(fila) for fila in niveles_originales[nivel_actual]]
    pos_pacman = [1, 1]
    pos_fantasma = [3, 8]
    niveles[nivel_actual][pos_pacman[0]][pos_pacman[1]] = "<"
    niveles[nivel_actual][pos_fantasma[0]][pos_fantasma[1]] = "👻"
    imprimir()


def reiniciar_todo():
    global vidas, puntaje, nivel_actual, niveles, niveles_originales
    vidas = 3
    puntaje = 0
    nivel_actual = 0
    niveles = copy.deepcopy(niveles_originales)
    reiniciar_nivel()


def jugar():
    imprimir()
    while True:
        if keyboard.is_pressed("q"):
            print("Saliendo del juego...")
            time.sleep(1)
            break
        elif keyboard.is_pressed("up"):
            mover_pacman(-1, 0)
            time.sleep(0.15)
        elif keyboard.is_pressed("down"):
            mover_pacman(1, 0)
            time.sleep(0.15)
        elif keyboard.is_pressed("left"):
            mover_pacman(0, -1)
            time.sleep(0.15)
        elif keyboard.is_pressed("right"):
            mover_pacman(0, 1)
            time.sleep(0.15)
    menu()


def menu():
    os.system("cls")
    print("🎮 PAC-MAN USIP 🎮")
    print("1. Jugar")
    print("2. Salir")
    op = input("Elige una opción: ")
    if op == "1":
        reiniciar_nivel()
        jugar()
    else:
        print("Saliendo...")
        exit()


# ---------- EJECUCIÓN ----------
menu()
