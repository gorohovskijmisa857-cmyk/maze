def save(maze, x, y,filename):
    with open(filename, 'w') as f:
        f.write(str(x))
        f.write('\n')
        f.write(str(y))
        f.write('\n')
        for row in maze:
            f.write(' '.join(row))
            f.write('\n')
def load(fname):
    with open(fname, 'r') as f:
        x=int(f.readline())
        y=int(f.readline())
        maze=[]
        for row in f.readlines():
            maze.append(row.split())
        return x,y,maze
def print_maze(maze):
    for row in maze:
        print(row)
maze = [
    ['.']*10,
    ['.']*10,
    ['.']*10,
    ['.']*10,
    ['.']*10,
    ['.']*10,
    ['.']*10,
    ['.']*10,
    ['.']*10,
    ['.']*10,
]
mouse_x=0
mouse_y=0
maze[0][0] = 'v'
maze[1][1] = '*'
maze[0][1] = '*'
maze[0][2] = '*'
for i in range(1,9):
    maze[i][i] = '*'
maze[3][5] = 'win'

print_maze(maze)

numbers_of_moves =0
moves = []
while True:
    maze[mouse_y][mouse_x] = '.'
    c = input('Where do we go?')
    print(c)
    if c == 's' and maze[(mouse_y+1)%10][mouse_x] !='*':
        mouse_y=(mouse_y+1)%10
        numbers_of_moves = numbers_of_moves+1
        moves.append(c)
    if c == 'a'and maze[mouse_y][(mouse_x-1)%10] !='*':
        mouse_x= (mouse_x - 1)%10
        numbers_of_moves = numbers_of_moves + 1
        moves.append(c)
    if c == 'd'and maze[mouse_y][(mouse_x+1)%10] !='*':
        mouse_x=(mouse_x + 1)%10
        numbers_of_moves = numbers_of_moves + 1
        moves.append(c)
    if c == 'w'and maze[(mouse_y-1)%10][mouse_x] !='*':
        mouse_y=(mouse_y - 1)%10
        numbers_of_moves = numbers_of_moves + 1
        moves.append(c)
    

    if numbers_of_moves % 3 == 0:
        print('autosave')
        maze[mouse_y][mouse_x] = 'v'
        save(maze, mouse_x, mouse_y, 'autosave.txt')
    if c == 'save':
        maze[mouse_y][mouse_x] = 'v'
        file_name = input('save name')+'.txt'
        save(maze, mouse_x, mouse_y, file_name)
    if c == 'load':
        try:
            file_name=input('load name')+'.txt'
            mouse_x, mouse_y, maze = load(file_name)
        except FileNotFoundError:
            print('file not found. try again')
    if maze[mouse_y][mouse_x] == 'win':
        print('win')
        break
    maze[mouse_y][mouse_x] = 'v'
    print_maze(maze)
