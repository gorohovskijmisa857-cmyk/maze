def save(maze, x, y,filename):
    # function of save.
    # save our current location
    with open(filename, 'w') as f:
        f.write(str(x)) # write x to save file
        f.write('\n')
        f.write(str(y)) # write y to the save file
        f.write('\n')
        # write maze to the save file
        for row in maze:
            f.write(' '.join(row))
            f.write('\n')
def load(fname):
    # load saved file
    with open(fname, 'r') as f:
        x=int(f.readline()) # read x coordinate
        y=int(f.readline()) # read y coordinate
        maze=[]
        for row in f.readlines(): # read maze
            maze.append(row.split())
        return x,y,maze
def print_maze(maze):
    for row in maze:
        print(row)
# create maze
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
maze[0][0] = 'v'# player
maze[1][1] = '*' # walls for maze
maze[0][1] = '*'
maze[0][2] = '*'
for i in range(1,9):
    maze[i][i] = '*'
maze[3][5] = 'win'

print_maze(maze)

numbers_of_moves =0
moves = []
while True:
    maze[mouse_y][mouse_x] = '.' # clear player position
    c = input('Where do we go?')  # read a command from keyboard
    print(c)
    # goes down
    if c == 's' and maze[(mouse_y+1)%10][mouse_x] !='*':

        mouse_y=(mouse_y+1)%10
        numbers_of_moves = numbers_of_moves+1
        moves.append(c)
    # goes left
    if c == 'a'and maze[mouse_y][(mouse_x-1)%10] !='*':
        mouse_x= (mouse_x - 1)%10
        numbers_of_moves = numbers_of_moves + 1
        moves.append(c)
    # goes right
    if c == 'd'and maze[mouse_y][(mouse_x+1)%10] !='*':
        mouse_x=(mouse_x + 1)%10
        numbers_of_moves = numbers_of_moves + 1
        moves.append(c)
    # goes up
    if c == 'w'and maze[(mouse_y-1)%10][mouse_x] !='*':
        mouse_y=(mouse_y - 1)%10
        numbers_of_moves = numbers_of_moves + 1
        moves.append(c)


    if numbers_of_moves == 27:
        print('you are really bad at this game')
    # autosave every 3 moves
    if numbers_of_moves % 3 == 0:
        print('autosave')
        maze[mouse_y][mouse_x] = 'v'
        save(maze, mouse_x, mouse_y, 'autosave.txt')
    # saves every thing
    if c == 'save':
        maze[mouse_y][mouse_x] = 'v'
        file_name = input('save name')+'.txt' # read file name from keyboard
        save(maze, mouse_x, mouse_y, file_name)
    if c == 'load': # load a maze from save file
        try:
            file_name=input('load name')+'.txt' # read from file name from keyboard
            mouse_x, mouse_y, maze = load(file_name)
        except FileNotFoundError: # if file does not exist
            print('file not found. try again')
    if maze[mouse_y][mouse_x] == 'win': # win condition
        print('win')
        break
    maze[mouse_y][mouse_x] = 'v'
    print_maze(maze)
