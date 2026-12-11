# contains loading logic

def load(fname):
    # load saved file
    with open(fname, 'r') as f:
        x=int(f.readline()) # read x coordinate
        y=int(f.readline()) # read y coordinate
        maze=[]
        for row in f.readlines(): # read maze
            maze.append(row.split())
        return x,y,maze
