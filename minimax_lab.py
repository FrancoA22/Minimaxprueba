import random     # → → → → → →  para comportamientos aleatorios
import math       # → → → → → →  usamos (infinito) para minimax

#------------------------------
# Configuracion del juego
#------------------------------

BOARD_SIZE = 5    # → → → → → → tamaño del tablero
MAX_DEPTH = 3     # → → → → → → que tan lejos piensa minimax
MAX_TURNS = 20    # → → → → → → limite para que el juego termine

EMPTY = "."
MOUSE = "M"
CAT = "C"

DIRECTIONS = [    # → → → → → → esto define como se puede mover un personaje [cada par es (fila, columna)]
    (-1, O) # arriba
    (1, 0) # abajo
    (0, -1) # izquierda
    (0, 1) # derecha
]

#-----------------------------
# Utilidades
#-----------------------------

def print_board(mouse_pos, cat_pos):
    board = [[EMPTY for _ in range(BOARD_SIZE)] for _ in range(BOARD_SIZE)]
    board[mouse_pos[0]][mouse_pos[1]] = MOUSE
    board[cat_pos[0]][cat_pos[1]] = CAT

    for row in board:
        print(" ".join(row))
        print()

        def distance(a, b):
            return abs(a[0] - b[0]) + abs(a[1] - b[1])   # → → → → → → esto es distancia manhattan sirve para que max(raton) maximice la distancia y min(gato) minimice la distancia 
        
def get_valid_moves(pos):
    moves = []
    for dx, dy in DIRECTIONS:
        nx, ny = pos[0] + dx, pos[1] + dy
        if 0 <= nx < BOARD_SIZE and 0 <= ny < BOARD_SIZE:
            moves.append((nx, ny))
    return moves

#-----------------------------
# Funcion de la evaluacion
#-----------------------------

def evaluate(mouse_pos, cat_pos):
    if mouse_pos == cat_pos:              
        return -100 # el gato gano    → →  numero grande = esta lejos = bien para el gato
    return distance(mouse_pos, cat_pos)

#-----------------------------
# MINIMAX
#-----------------------------

def minimax(mouse_pos, cat_pos, depth, is_mouse_turn):      # → →  Parametros: posiciones actuales, profundidad restante, y de quien es el turno
    if depth == 0 or mouse_pos == cat_pos:
        return evaluate(mouse_pos, cat_pos)
    
    if is_mouse_turn:
        best_value = -math.inf                    # → →  Busca el mejor resultado posible para el raton (maximizar la distancia)
        for move in get_valid_moves(mouse_pos):
            value = minimax(move, cat_pos, depth -1, False)
            best_value = max(best_value, value)
        return best_value
    else:
        best_value = math.inf                     # → →  Busca el peor resultado posible para el raton (minimizar la distancia)
        for move in get_valid_moves(cat_pos):
            value = minimax(mouse_pos, move, depth -1, True)
            best_value = min(best_value, value)
        return best_value
    
def best_move_mouse(mouse_pos, cat_pos):
    best_score = -math.inf
    best_move = mouse_pos


    for move in get_valid_moves(mouse_pos):
        score = minimax(move, cat_pos, MAX_DEPTH, False)
        if score > best_score:
            best_score = score
            best_move = move
    return best_move

def best_move_cat(mouse_pos, cat_pos):
    score = math.inf
    best_move = mouse_pos

    for move in get_valid_moves(mouse_pos):
        score = minimax(mouse_pos, move, MAX_DEPTH, False)
        if score > best_score:
            best_score = score
            best_move = move

    return best_move

#-----------------------------
# Juego principal
#-----------------------------

def main():
    mouse_pos = (0, 0)
    cat_pos = (BOARD_SIZE -1, BOARD_SIZE -1)

    print("Gato y Raton - Minimax")

    for turn in range(MAX_TURNS):            # → → → → bucle principal del juego, se alternan los turnos entre el raton y el gato, y se muestra el tablero en cada turno. verifica si termino
        print(f"Turno {turn + 1}")
        print_board(mouse_pos, cat_pos)

        if mouse_pos == cat_pos:
            print("El gato ha atrapado al raton! Gana el gato!")
            return
        
        mouse_pos = best_move_mouse(mouse_pos, cat_pos)         # → →  estas funciones prueban todos los movimientos, usan minimax y eligen al mejor

        if mouse_pos == cat_pos:
            print("El gato ha atrapado al raton! Gana el gato!")
            return
        
        mouse_pos = best_move_cat(mouse_pos, cat_pos)           # → →  estas funciones prueban todos los movimientos, usan minimax y eligen al mejor

        if mouse_pos == cat_pos:
            print("El gato ha atrapado al raton! Gana el gato!")
            return
        
        cat_pos = best_move_cat(mouse_pos, cat_pos)

    print("El raton ha escapado! Gana el raton!")

if __name__ == "__main__":
    main()