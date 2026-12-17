# Model-Based Grid Navigation

world = [
            ["S",".","#","#"],
            ["#",".",".","#"],
            ["#",".",".","."],
            ["#","#","#","G"],
]

start , goal = (0,0),(3,3)
position = start 
visited = {start}
known = {start:"Free"}
route = [start]
moves = [(0,1),(1,0),(0,-1),(-1,0)]


while route:
    if position == goal:
        print("Goal reached!")
        break
    next_position = None
    for cr , cc in moves:
        nr,nc = position[0]+cr , position[1]+cc
        if not( 0<=nr<4 and 0<=nc<4):
            continue
        neighbor = (nr,nc)
        if neighbor not in known:
            if (world[nr][nc] =="#"):
                known[neighbor]="Blocked"
            else:
                known[neighbor]="Free"
        if (known[neighbor]=="Free" and neighbor not in visited):
            next_position = neighbor
            break
    if next_position is not None:
        position=next_position
        visited.add(position)
        route.append(position)
        print("Move to : ",position)
    elif len(route)>1:
        route.pop()
        position = route[-1]
        print("Backtrack to : ", position)
    else:
        print('Goal is not reachable')
        break

if (position==goal):
    print("Final Path : ", route)
    print("Total Steps : ", len(route)-1)
    print("Blocked places :", sorted(p for p in known if known[p]=="Blocked"))
