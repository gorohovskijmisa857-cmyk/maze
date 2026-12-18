from load import load
from save import save


class MazeGame: # oop
    def __init__(self): # describe how to create MazeGame Objectcx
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
        print("""
press w to go up 
press a to go left
press s to go down
press d to go right
write save to save the game 
write load to load the game 
'*' - wall 
win - get to the win to end the game
'v' - player 
        """)
        while True:
            self.maze[self.mouse_y][self.mouse_x] = '.' # clear player position
            c = input('Where do we go?')  # read a command from keyboard
            print(c)
            # goes down
            if c == 's' and self.maze[(self.mouse_y+1)%10][self.mouse_x] !='*':

                self.mouse_y=(self.mouse_y+1)%10 # change player position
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
                print('you are really bad at this game') #debug message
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
            if move == 'w':# count number of moves up
                up+=1
            if move == 'a':# count number of moves left
                left+=1
            if move == 'd':# count number of moves right
                right+=1
            if move == 's':# count number of moves down
                down+=1
        print(f'you took {up} moves up')
        print(f'you took {down} moves down')
        print(f'you took {left} moves left')
        print(f'you took {right} moves right')


    def print_maze(self, maze):
        for row in maze:
            print(row)
