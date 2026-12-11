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

class MazeGame:
    def __init__(self):
        # create maze
        self.maze = [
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
        self.mouse_x=0
        self.mouse_y=0
        self.maze[0][0] = 'v'# player
        self.maze[1][1] = '*' # walls for maze
        self.maze[0][1] = '*'
        self.maze[0][2] = '*'
        for i in range(1,9):
            self.maze[i][i] = '*'
        self.maze[3][5] = 'win'

        self.print_maze(self.maze)

    def start(self):
        numbers_of_moves =0
        moves = []
        while True:
            self.maze[self.mouse_y][self.mouse_x] = '.' # clear player position
            c = input('Where do we go?')  # read a command from keyboard
            print(c)
            # goes down
            if c == 's' and self.maze[(self.mouse_y+1)%10][self.mouse_x] !='*':

                self.mouse_y=(self.mouse_y+1)%10
                numbers_of_moves = numbers_of_moves+1
                moves.append(c)
            # goes left
            if c == 'a'and self.maze[self.mouse_y][(self.mouse_x-1)%10] !='*':
                self.mouse_x= (self.mouse_x - 1)%10
                numbers_of_moves = numbers_of_moves + 1
                moves.append(c)
            # goes right
            if c == 'd'and self.maze[self.mouse_y][(self.mouse_x+1)%10] !='*':
                self.mouse_x=(self.mouse_x + 1)%10
                numbers_of_moves = numbers_of_moves + 1
                moves.append(c)
            # goes up
            if c == 'w'and self.maze[(self.mouse_y-1)%10][self.mouse_x] !='*':
                self.mouse_y=(self.mouse_y - 1)%10
                numbers_of_moves = numbers_of_moves + 1
                moves.append(c)


            if numbers_of_moves == 27:
                print('you are really bad at this game')
            # autosave every 3 moves
            if numbers_of_moves % 3 == 0:
                print('autosave')
                self.maze[self.mouse_y][self.mouse_x] = 'v'
                save(self.maze, self.mouse_x, self.mouse_y, 'autosave.txt')
            # saves every thing
            if c == 'save':
                self.maze[self.mouse_y][self.mouse_x] = 'v'
                file_name = input('save name')+'.txt' # read file name from keyboard
                save(self.maze, self.mouse_x, self.mouse_y, file_name)
            if c == 'load': # load a maze from save file
                try:
                    file_name=input('load name')+'.txt' # read from file name from keyboard
                    self.mouse_x, self.mouse_y, self.maze = load(file_name)
                except FileNotFoundError: # if file does not exist
                    print('file not found. try again')
            if self.maze[self.mouse_y][self.mouse_x] == 'win': # win condition
                print('win')
                self.finalreport(numbers_of_moves,moves)
                print(moves)
                break
            self.maze[self.mouse_y][self.mouse_x] = 'v'
            self.print_maze(self.maze)
    def finalreport(self,numbers_of_moves,moves): # print statistic of moves in the end of a game
        print(f'you took {numbers_of_moves} moves to finish this level ')
        up=0
        down=0
        left=0
        right=0
        for move in moves:
            if move == 'w':
                up+=1
            if move == 'a':
                left+=1
            if move == 'd':
                right+=1
            if move == 's':
                down+=1
        print(f'you took {up} moves up')
        print(f'you took {down} moves down')
        print(f'you took {left} moves left')
        print(f'you took {right} moves right')


    def print_maze(self, maze):
        for row in maze:
            print(row)

MazeGame().start()