# contains saving logic

def save(maze, x, y,filename):
    # function of save.
    # save our current location
    with open(filename, 'w') as f:
        f.write(str(x)) # write x to save file
        f.write('\n') # new line character
        f.write(str(y)) # write y to the save file
        f.write('\n')
        # write maze to the save file
        for row in maze:
            f.write(' '.join(row))
            f.write('\n')