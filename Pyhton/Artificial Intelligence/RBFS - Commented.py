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

    Children = list(set(Children))
    return Children


def H(State):
    x, y = State
    return abs(y - 2)


def RBFS(State, Level=0, f_limit=float('inf')):
    f = Level + H(State)                                # F(n) = G(n) + H(n)

    x, y = State
    if y == 2:                                          # Is element the goal?
        return [State], f

    Children = []
    for Child in Successors(State):                     # Child's F(n) can't be lower than the parent's
        value = max (Level +1 + H(Child), f)
        Children.append((Child, value))

    while Children:
        Children.sort(key=lambda x: x[1])               # Sort children 
        best, best_f = Children[0]                      # Save the best child
        second_best_f = Children[1][1]                  # Save the second best child

        if best_f > f_limit:                            # Return if the f_limit is exceeded
            return None, best_f

        result, new_f = RBFS(                           # Recursion
            best,
            Level + 1,
            min(f_limit, second_best_f)
        )

        Children[0] = (best, new_f)                     # In case of return from a branch, update child's f

        if result:                                      # Return results
            return [State] + result, new_f

    return None, float('inf')                           # Failure


FirstState = (0, 0)
Solution, Fn = RBFS(FirstState)

if Solution:
    print("RBFS Solution path:")
    print(" --> ".join(str(Step) for Step in Solution))
else:
    print("Failure")
