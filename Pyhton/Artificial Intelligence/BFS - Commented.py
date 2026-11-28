from collections import deque


# Function for creating children, 
# returns a set of all possible children
def Successors(State):
    x, y = State
    Children = []
    
    Children.append((x , 4))                    # Fill up Jug4
    Children.append((3 , y))                    # Fill up Jug3
    Children.append((x , 0))                    # Empty Jug4
    Children.append((0 , y))                    # Empty Jug3
    Remaining = 4 - y
    Pour = min(x , Remaining)
    Children.append((x - Pour , y + Pour))      # Pour Jug3 into Jug4
    Remaining = 3 - x
    Pour = min(y , Remaining)
    Children.append((x + Pour , y - Pour))      # Pour Jug4 into Jug3

    return Children


# BFS algorithm Function
# returns the solution path from beginning to end
def BFS(State):
    Frontier = deque([State])
    Visited = set([State])
    Parent = {State: None}

    while Frontier:                             # Loop until Frontier is empty and there are no more elements to be checked
        Element = Frontier.popleft()            # Get the first elemenet in queue
        Visited.add(Element)                    # Add the element to Visited to avoid repetitive expansions

        x , y = Element
        if y == 2:                              # Is element the goal?
            Path = []
            while Element is not None:
                Path.append(Element)            
                Element = Parent[Element]
            Path.reverse()
            return Path                         # If yes, return solution path

        for Child in Successors(Element):       # If not, create the element's successors
            if Child not in Visited and Child not in Frontier:
                Parent[Child] = Element
                Frontier.append(Child)

    return None                                 # Failure


# Main function
FirstState = (0 , 0)
Solution = BFS(FirstState)                      # Starts BFS algorithm 

if Solution:                                    # Prints the solution path
    print("BFS Solution path:")
    print(" --> ".join(str(Step) for Step in Solution))
else:
    print("Failure") 

