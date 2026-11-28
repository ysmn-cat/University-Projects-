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
    
# IDS algorithm function
# returns Visited as the solution path from beginning to end
def IDS(Element, Visited = None, Level = 0):
    if Visited is None:
        Visited = deque()
    
    Visited.append(Element)                     # Add the element to Visited to avoid repetitive expansions

    x, y = Element
    if y == 2:                                  # Is element the goal?
        return list(Visited)                    # If yes, return solution path
        
    if Level == 0:                              # Have we reached the level limit for expansion?
        Visited.pop()
        return None                             # If yes, backtrack

    for Child in Successors(Element):           # If not, create the element's successors
        if Child not in Visited:
            Result = IDS(Child, Visited, Level - 1)
            if Result is not None:
                return Result

    Visited.pop()                               # Backtracking and releasing elements to try repetative expansion
    return None                                 # Failure


FirstState = (0, 0)
Level = 0
while True:                                     # Loop until reaching an answer
    Solution = IDS(FirstState, None, Level)
    if Solution is not None:
        break
    Level += 1                                  # Level up to expand once again from the start

if Solution:
    print("IDS Solution path:")
    print(" --> ".join(str(Step) for Step in Solution))
else:
    print("Failure")
