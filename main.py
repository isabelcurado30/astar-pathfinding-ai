import pygame
import math
from queue import PriorityQueue

pygame.init()

GRID_SIZE = 600
PANEL_WIDTH = 320
WIDTH = GRID_SIZE + PANEL_WIDTH
HEIGHT = GRID_SIZE
ROWS = 30

WIN = pygame.display.set_mode ((WIDTH, HEIGHT))
pygame.display.set_caption ("Visualización del Algoritmo A* para Navegación Autónoma")

FONT = pygame.font.Font ("Lexend-VariableFont_wght.ttf", 18)
TITLE_FONT = pygame.font.Font ("Lexend-VariableFont_wght.ttf", 30)

BG_COLOR = (245,246,250)
GRID_COLOR = (220,221,225)
NODE_COLOR = (255,255,255)

START_COLOR = (149,225,211)      
END_COLOR = (255,183,197)        
BARRIER_COLOR = (186,200,214)    

OPEN_COLOR = (197,225,255)       
CLOSED_COLOR = (221,203,255)     
PATH_COLOR = (255,230,160)       

PANEL_COLOR = (240,241,245)
TEXT_COLOR = (80,85,95)

CAR_COLOR = (140,210,255)


class Spot:

    def __init__ (self, row, col, width, total_rows):

        self.row = row
        self.col = col

        self.x = col * width
        self.y = row * width

        self.color = NODE_COLOR
        self.neighbors = []

        self.width = width
        self.total_rows = total_rows

    def get_pos (self):
        return self.row,self.col

    def is_barrier (self):
        return self.color == BARRIER_COLOR

    def reset (self):
        self.color = NODE_COLOR

    def make_start (self):
        self.color = START_COLOR

    def make_barrier (self):
        self.color = BARRIER_COLOR

    def make_end (self):
        self.color = END_COLOR

    def make_open (self):
        self.color = OPEN_COLOR

    def make_closed (self):
        self.color = CLOSED_COLOR

    def make_path (self):
        self.color = PATH_COLOR

    def draw (self, win):

        pygame.draw.rect (
            win,
            self.color,
            (self.x, self.y, self.width, self.width)
        )

    def update_neighbors (self, grid):

        self.neighbors = []

        dirs = [
            (-1, 0), (1, 0), (0, -1), (0, 1),
            (-1, -1), (1, 1), (-1, 1), (1, -1)
        ]

        for d in dirs:

            r = self.row + d [0]
            c = self.col + d [1]

            if 0 <= r < self.total_rows and 0 <= c < self.total_rows:

                if not grid [r][c].is_barrier():
                    self.neighbors.append (grid [r][c])


def heuristic (p1, p2):

    x1, y1 = p1
    x2, y2 = p2

    return math.sqrt ((x1 - x2) **2 + (y1 - y2) **2)


def reconstruct_path (came_from, current, draw):

    path = []

    while current in came_from:

        current = came_from [current]

        current.make_path()
        path.append (current)

        draw()

    return path [::-1]


def algorithm (draw, grid, start, end):

    count = 0

    open_set = PriorityQueue()
    open_set.put ((0, count, start))

    came_from = {}

    g_score = {spot: float ("inf") for row in grid for spot in row}
    g_score [start] = 0

    f_score = {spot: float ("inf") for row in grid for spot in row}
    f_score [start] = heuristic (start.get_pos(), end.get_pos())

    open_set_hash = {start}

    while not open_set.empty():

        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                pygame.quit()

        current = open_set.get() [2]
        open_set_hash.remove (current)

        if current == end:

            path = reconstruct_path (came_from, end, draw)
            end.make_end()

            return path

        for neighbor in current.neighbors:

            temp_g = g_score [current] + 1

            if temp_g < g_score [neighbor]:

                came_from [neighbor] = current
                g_score [neighbor] = temp_g

                f_score [neighbor] = temp_g + heuristic (neighbor.get_pos(), end.get_pos())

                if neighbor not in open_set_hash:

                    count += 1
                    open_set.put ((f_score [neighbor], count, neighbor))
                    open_set_hash.add (neighbor)

                    neighbor.make_open()

        draw()

        if current != start:
            current.make_closed()

    return []


def make_grid (rows, width):

    grid = []
    gap = width // rows

    for i in range (rows):

        grid.append ([])

        for j in range (rows):

            spot = Spot (i, j, gap, rows)
            grid [i].append (spot)

    return grid


def draw_grid (win, rows, width):

    gap = width // rows

    for i in range (rows):
        pygame.draw.line (win, GRID_COLOR, (0, i * gap), (width, i * gap))

    for j in range (rows):
        pygame.draw.line (win, GRID_COLOR, (j * gap, 0),(j * gap, width))


def draw_panel (win):

    pygame.draw.rect (
        win,
        PANEL_COLOR,
        (GRID_SIZE, 0, PANEL_WIDTH, HEIGHT)
    )

    title = TITLE_FONT.render ("Algoritmo A*", True, TEXT_COLOR)

    win.blit (title, (GRID_SIZE + 40, 40))

    instructions = [

        "CONTROLES",
        "",
        "Click Izquierdo:",
        "Inicio / Destino / Obstáculo",
        "",
        "Click Derecho:",
        "Borrar Casilla",
        "",
        "ESPACIO:",
        "Ejecutar Algoritmo",
        "",
        "C:",
        "Limpiar Mapa"
    ]

    y = 140

    for line in instructions:

        text = FONT.render (line, True, TEXT_COLOR)

        win.blit (text, (GRID_SIZE + 40, y))

        y += 28


def draw (win, grid, rows, width):

    win.fill (BG_COLOR)

    for row in grid:
        for spot in row:
            spot.draw (win)

    draw_grid (win, rows, width)

    draw_panel (win)

    pygame.display.update()


def get_clicked_pos (pos, rows, width):

    gap = width // rows

    x,y = pos

    row = y // gap
    col = x // gap

    return row, col


def animate_car (win, path):

    for spot in path:

        pygame.draw.circle (
            win,
            CAR_COLOR,
            (spot.x + spot.width // 2, spot.y + spot.width // 2),
            spot.width // 3
        )

        pygame.display.update()

        pygame.time.delay (70)


def main (win, width):

    grid = make_grid (ROWS, GRID_SIZE)

    start = None
    end = None

    run = True

    while run:

        draw (win, grid, ROWS, GRID_SIZE)

        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                run = False

            if pygame.mouse.get_pressed() [0]:

                pos = pygame.mouse.get_pos()

                if pos[0] > GRID_SIZE:
                    continue

                row,col = get_clicked_pos (pos, ROWS, GRID_SIZE)

                spot = grid[row][col]

                if not start and spot != end:

                    start = spot
                    start.make_start()

                elif not end and spot != start:

                    end = spot
                    end.make_end()

                elif spot != end and spot != start:

                    spot.make_barrier()

            if pygame.mouse.get_pressed() [2]:

                pos = pygame.mouse.get_pos()

                if pos[0] > GRID_SIZE:
                    continue

                row,col = get_clicked_pos (pos, ROWS, GRID_SIZE)

                spot = grid [row][col]

                spot.reset()

                if spot == start:
                    start = None

                if spot == end:
                    end = None

            if event.type == pygame.KEYDOWN:

                if event.key == pygame.K_SPACE and start and end:

                    for row in grid:
                        for spot in row:
                            spot.update_neighbors (grid)

                    path = algorithm (
                        lambda: draw (win, grid, ROWS, GRID_SIZE),
                        grid,
                        start,
                        end
                    )

                    animate_car (win, path)

                if event.key == pygame.K_c:

                    start = None
                    end = None

                    grid = make_grid (ROWS, GRID_SIZE)

    pygame.quit()

main (WIN, WIDTH)