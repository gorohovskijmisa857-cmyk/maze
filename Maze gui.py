"""Maze game with a graphical interface (tkinter).

Controls: W A S D or the arrow keys.
Save files use the same format as the console version:
line 1 = x, line 2 = y, then 10 rows of the maze.
"""
import tkinter as tk
from tkinter import filedialog, messagebox

SIZE = 10          # maze is 10 x 10
CELL = 50          # cell size in pixels
START_X, START_Y = 0, 4

COLORS = {
    'bg': '#f4f1ea',
    'grid': '#d8d2c4',
    'wall': '#3b3a36',
    'win': '#4caf50',
    'player': '#e5533d',
}

# ---------- levels (x = 0, y = 4 for every level) ----------
LEVELS = [
"""\
* . . . * . . . . *
* * * . * . * * * .
* * . . . . . . * .
* * . * * * * . * .
v * . * win . * . . .
. . . * . . * * * *
* * . * * . . . . .
. * . . * * * * * .
. * * . . . . . * .
* . . . * * * . . .""",
"""\
. . . * . . . . . .
* * . * . * * * * .
* . . . . * . . . .
. * * * * * . * * *
v . . . . . . * . *
* * * * . * * * . .
. . . * . . . . . *
. * . * * * * * . .
. * . . . . . * win .
. * * * * * . . . .""",
"""\
. . . . . . . . . .
. * * * * * * * * .
. * . . . . . . * .
. * . * * * * . * .
v * . * win . * . * .
. * . * . . * . * .
. * . . . . * . * .
. * * * * * * . * .
. . . . . . . . * .
* * * * * * * * * .""",
"""\
* * * * . . . . . .
. . . * . * * * * .
. * . . . * win . * .
. * * * * * . . * .
v . . . . * * . * .
* * * * . . . . * .
. . . * * * * . * .
. * . . . . * . . .
. * * * * . * * * .
. . . . . . . . . .""",
"""\
* . * . . . * . . win
* . * . * . * . * .
* . * . * . * . * .
* . * . * . * . * .
v . . . * . . . * *
. . * . * * * * * .
. . * . . . . . . .
. . * * * * * * * .
. . . . . . . . * *
* * * * * * * * . .""",
"""\
. . . . . . . . . .
. * * * * * * * * .
. * . . . . . . * .
. * . * * * * . * .
v * . * win . * . * .
. * . * . . * . * .
. * . . * . . . * .
. * . * * * * * * .
. . . . . . . . . *
* * * * * * * * . .""",
"""\
* . . * . . . * . win
* * . * . * . * . .
* * . . . * . . . *
* * * * * * * * . .
v . . . . . . * . *
* * * * * * . . . .
. . . . . * * * * .
. * * * . . . . * .
. * . * * * * . * .
. . . . . . . . . .""",
]


def parse_level(text):
    """Turn level text into a list of rows. The player 'v' becomes '.'."""
    maze = [row.split() for row in text.strip().splitlines()]
    for row in maze:
        for i, cell in enumerate(row):
            if cell == 'v':
                row[i] = '.'
    return maze


def save(maze, x, y, filename):
    # same format as the console version: x, y, then the maze with 'v'
    with open(filename, 'w') as f:
        f.write(str(x) + '\n')
        f.write(str(y) + '\n')
        for r, row in enumerate(maze):
            cells = ['v' if (r == y and c == x) else cell
                     for c, cell in enumerate(row)]
            f.write(' '.join(cells) + '\n')


def load(filename):
    with open(filename, 'r') as f:
        x = int(f.readline())
        y = int(f.readline())
        maze = [line.split() for line in f.readlines() if line.strip()]
    for row in maze:
        for i, cell in enumerate(row):
            if cell == 'v':
                row[i] = '.'
    return x, y, maze


class MazeGame:
    # direction -> (dx, dy, how the player triangle points)
    MOVES = {
        'w': (0, -1, 'up'),
        's': (0, 1, 'down'),
        'a': (-1, 0, 'left'),
        'd': (1, 0, 'right'),
    }

    def __init__(self, root):
        self.root = root
        root.title('Maze')
        root.configure(bg=COLORS['bg'])
        root.resizable(False, False)

        # top panel: level choice + buttons
        top = tk.Frame(root, bg=COLORS['bg'])
        top.pack(padx=10, pady=(10, 5), fill='x')

        tk.Label(top, text='Level:', bg=COLORS['bg']).pack(side='left')
        self.level_var = tk.StringVar(value='1')
        level_menu = tk.OptionMenu(
            top, self.level_var,
            *[str(i + 1) for i in range(len(LEVELS))],
            command=lambda v: self.start_level(int(v) - 1))
        level_menu.pack(side='left', padx=(4, 12))

        tk.Button(top, text='Restart', command=self.restart).pack(side='left')
        tk.Button(top, text='Save', command=self.save_game).pack(side='left', padx=4)
        tk.Button(top, text='Load', command=self.load_game).pack(side='left')

        # the maze itself
        self.canvas = tk.Canvas(root, width=SIZE * CELL, height=SIZE * CELL,
                                bg='white', highlightthickness=0)
        self.canvas.pack(padx=10, pady=5)

        # bottom panel: move counter and messages
        self.status = tk.Label(root, text='', bg=COLORS['bg'],
                               font=('Arial', 12), anchor='w')
        self.status.pack(padx=10, pady=(0, 10), fill='x')

        for key in ('w', 'a', 's', 'd', 'W', 'A', 'S', 'D'):
            root.bind('<' + key + '>', lambda e, k=key.lower(): self.move(k))
        root.bind('<Up>', lambda e: self.move('w'))
        root.bind('<Down>', lambda e: self.move('s'))
        root.bind('<Left>', lambda e: self.move('a'))
        root.bind('<Right>', lambda e: self.move('d'))

        self.level = 0
        self.start_level(0)

    # ---------- game state ----------
    def start_level(self, index):
        self.level = index
        self.level_var.set(str(index + 1))
        self.maze = parse_level(LEVELS[index])
        self.x, self.y = START_X, START_Y
        self.numbers_of_moves = 0
        self.moves = []
        self.facing = 'down'
        self.finished = False
        self.message = 'Use W A S D or the arrow keys'
        self.draw()

    def restart(self):
        self.start_level(self.level)

    def move(self, c):
        if self.finished:
            return
        dx, dy, facing = self.MOVES[c]
        self.facing = facing
        new_x = (self.x + dx) % SIZE   # wrap around the edges, like the console version
        new_y = (self.y + dy) % SIZE
        if self.maze[new_y][new_x] == '*':
            self.message = 'Wall!'
            self.draw()
            return

        self.x, self.y = new_x, new_y
        self.numbers_of_moves += 1
        self.moves.append(c)
        self.message = ''

        if self.numbers_of_moves == 27:
            self.message = 'you are really bad at this game'

        # autosave every 3 moves
        if self.numbers_of_moves % 3 == 0:
            save(self.maze, self.x, self.y, 'autosave.txt')
            if not self.message:
                self.message = 'autosave'

        self.draw()

        if self.maze[self.y][self.x] == 'win':
            self.finished = True
            self.win()

    def win(self):
        text = 'You won in {} moves!'.format(self.numbers_of_moves)
        if self.level + 1 < len(LEVELS):
            if messagebox.askyesno('win', text + '\n\nGo to the next level?'):
                self.start_level(self.level + 1)
        else:
            messagebox.showinfo('win', text + '\n\nThat was the last level!')

    # ---------- save / load ----------
    def save_game(self):
        name = filedialog.asksaveasfilename(defaultextension='.txt',
                                            filetypes=[('Save files', '*.txt')])
        if name:
            save(self.maze, self.x, self.y, name)
            self.message = 'saved'
            self.draw()

    def load_game(self):
        name = filedialog.askopenfilename(filetypes=[('Save files', '*.txt')])
        if not name:
            return
        try:
            self.x, self.y, self.maze = load(name)
        except (FileNotFoundError, ValueError):
            messagebox.showerror('load', 'Could not load this file. Try again.')
            return
        self.finished = False
        self.message = 'loaded'
        self.draw()

    # ---------- drawing ----------
    def draw(self):
        cv = self.canvas
        cv.delete('all')
        for r in range(SIZE):
            for c in range(SIZE):
                x0, y0 = c * CELL, r * CELL
                x1, y1 = x0 + CELL, y0 + CELL
                cell = self.maze[r][c]
                if cell == '*':
                    cv.create_rectangle(x0, y0, x1, y1, fill=COLORS['wall'],
                                        outline=COLORS['wall'])
                else:
                    cv.create_rectangle(x0, y0, x1, y1, fill='white',
                                        outline=COLORS['grid'])
                if cell == 'win':
                    cv.create_rectangle(x0 + 4, y0 + 4, x1 - 4, y1 - 4,
                                        fill=COLORS['win'], outline='')
                    cv.create_text((x0 + x1) / 2, (y0 + y1) / 2, text='WIN',
                                   fill='white', font=('Arial', 11, 'bold'))
        self.draw_player()
        self.status.config(text='Level {}   Moves: {}   {}'.format(
            self.level + 1, self.numbers_of_moves, self.message))

    def draw_player(self):
        x0, y0 = self.x * CELL, self.y * CELL
        m = 10  # margin inside the cell
        left, right = x0 + m, x0 + CELL - m
        top, bottom = y0 + m, y0 + CELL - m
        mid_x, mid_y = x0 + CELL / 2, y0 + CELL / 2
        points = {
            'down':  [left, top, right, top, mid_x, bottom],
            'up':    [left, bottom, right, bottom, mid_x, top],
            'left':  [right, top, right, bottom, left, mid_y],
            'right': [left, top, left, bottom, right, mid_y],
        }[self.facing]
        self.canvas.create_polygon(points, fill=COLORS['player'],
                                   outline='#a83222', width=2)


if __name__ == '__main__':
    root = tk.Tk()
    MazeGame(root)
    root.mainloop()