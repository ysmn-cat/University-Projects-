from collections import deque


def Successors(State):
    x, y = State
    Children = []
    
    Children.append((x , 4))
    Children.append((3 , y))
    Children.append((x , 0))
    Children.append((0 , y))
    Remaining = 4 - y
    Pour = min(x , Remaining)
    Children.append((x - Pour , y + Pour))
    Remaining = 3 - x
    Pour = min(y , Remaining)
    Children.append((x + Pour , y - Pour))

    return Children
    

# DFS algorithm Function
# returns Visited as the solution path from beginning to end 
def DFS(Element, Visited=None):
    if Visited is None:
        Visited = deque()

    Visited.append(Element)                     # Add the element to Visited to avoid repetitive expansions

    x, y = Element
    if y == 2:                                  # Is element the goal?
        return list(Visited)                    # If yes, return solution path

    for Child in Successors(Element):           # If not, create the element's successors
        if Child not in Visited:
            Result = DFS(Child, Visited)
            if Result is not None:
                return Result

    Visited.pop()                               # Backtracking and releasing elements to try repetative expansion
    return None                                 # Failure


FirstState = (0, 0)
Solution = DFS(FirstState)

if Solution:
    print("DFS Solution path:")
    print(" --> ".join(str(Step) for Step in Solution))
else:
    print("Failure")
