def water_jug_problem(capacity_x,capacity_y,target_x,target_y):
    def get_successors(x,y):

        successors=[]
        #Fill x
        successors.append((capacity_x,y))
        #Fill y
        successors.append((x,capacity_y))
        #Empty x
        successors.append((0,y))
        #Empty y
        successors.append((x,0))
        #Pour x into y
        amount=min(x,capacity_y-y)
        successors.append((x-amount,y+amount))
        #Pour y inti x
        amount=min((y,capacity_x-x))
        successors.append((x+amount,y-amount))
        return successors

    initial_state=(0,0)
    queue=[(intitial_state,[])] #queue of (state,path) tuples
    visited=[initial_state]

    while queue;
    (x,y),path=queue.pop(0)

    if(x,y)==(target_x,target_y):
        return path+[(x,y)] #Add the final state to path
    
    for next_x,next_y in get_successors(x,y):
        next_state=(next_x,next_y)
        if next_state not in visited:
            visited.add(next_state)
            queue.append((next_state,path+[(x,y)])) #Append current state to 
    
    
    return None #No solution found


#Example usage
capacity_x=4
capacity_y=3
target_x=2
target_y=0

solution=water_jug_problem(capacity_x,capacity_y,target_x,target_y)

if