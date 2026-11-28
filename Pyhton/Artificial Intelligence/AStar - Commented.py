import heapq
from collections import deque


def Successors(State):
    x, y = State
    Children = []

    Children.append((x, 4))
    Children.append((3, y))
    Children.append((x, 0))
    Children.append((0, y))
    Remaining = 4 - y
    Pour = min(x, Remaining)
    Children.append((x - Pour, y + Pour))
    Remaining = 3 - x
    Pour = min(y, Remaining)
    Children.append((x + Pour, y - Pour))

    return Children


# Hueristic function
def H(State):
    x, y = State
    return abs(y - 2)


# A* algorithm function
# Returns the solution path from beginning to end
def AStar(State):
    Frontier = []
    heapq.heappush(Frontier, (H(State), 0, State))                    # Frontier defined as priority queue
    Visited = set([State])
    Parent = {State: None}
    BestF = {State: H(State)}                                         # Tracking the lowest F(n)s for new and repetitive states

    while Frontier:
        F, Level, Element = heapq.heappop(Frontier)                   # Get the first element in queue (with the lowest F(n))
        Visited.add(Element)

        x, y = Element
        if y == 2:                                                    # Is element the goal?
            Path = []
            while Element is not None:
                Path.append(Element)
                Element = Parent[Element]
            Path.reverse()
            return Path                                               # If yes, return solution path

        for Child in Successors(Element):                             # If not, create the element's successors
            NewLevel = Level + 1                                      # The successor's G(n) will be equal to its level
            NewF = NewLevel + H(Child)                                # F(n) = G(n) + H(n)

            if Child not in Visited and Child not in BestF:
                Parent[Child] = Element
                BestF[Child] = NewF
                heapq.heappush(Frontier, (NewF, NewLevel, Child))

            elif Child in Frontier and NewF < BestF[Child]:
                Parent[Child] = Element
                BestF[Child] = NewF
                heapq.heappush(Frontier, (NewF, NewLevel, Child))

            elif Child in Visited and NewF < BestF[Child]:
                Visited.remove(Child)
                Parent[Child] = Element
                BestF[Child] = NewF
                heapq.heappush(Frontier, (NewF, NewLevel, Child))

    return None                                                        # Failure

FirstState = (0 , 0)
Solution = AStar(FirstState)

if Solution:
    print("A* Solution path:")
    print(" --> ".join(str(Step) for Step in Solution))
else:
    print("Failure")