import time
from collections import deque

Subjects = {1: 'Artificial Intelligence', 2: 'Data Base', 3: 'Operating Systems', 4: 'Data Structure'}
Times = {1: '8-10', 2: '10-12', 3: '14-16'}
Classes = {1: '105', 2: '206'}
Domain = {
    1: [(1,1), (1,2), (2,1), (2,2), (3,1), (3,2)],
    2: [(1,1), (1,2), (2,1), (2,2), (3,1), (3,2)],
    3: [(1,1), (1,2), (2,1), (2,2), (3,1), (3,2)],
    4: [(1,1), (1,2), (2,1), (2,2), (3,1), (3,2)]
}


def Constraints(Subject, Value, Assignment):
    t_new, c_new = Value
    if Subject == 1 and t_new == 1:
        return True
    for Step in Assignment:
        t, c = Assignment[Step]
        if Subject != Step and t_new == t and c_new == c:
            return True
    return False


# Identical to RemoveInconsistantValues(Xi,Xj) pseudocode in the textbook
def RemoveInconsistentValues(Xi, Xj):
    removed = False
    for x in Domain[Xi][:]:
        Satisfied = False
        for y in Domain[Xj]:
            if not Constraints (Xi, x, {Xj:y}):
                Satisfied = True
                break

        if not Satisfied:
            Domain[Xi].remove(x)
            removed = True

    return removed


# Identical to AC-3(csp) pseudocode in the textbook
def AC3():
    queue = deque()
    for Xi in Domain:
        for Xj in Domain:
            if Xi != Xj:
                queue.append((Xi, Xj))

    while queue:
        Xi, Xj = queue.popleft()
        if RemoveInconsistentValues(Xi, Xj):
            for Xk in Domain:
                # Neighbors of Xi would be every other variable that isn't Xi nor Xj
                if Xk != Xi and Xk != Xj:
                    queue.append((Xk, Xi))
    return True


def CSP(Assignment):
    

    if len(Assignment) == 4:
        return Assignment

    for Subject in range(1,5):
        if Subject not in Assignment:
            break

    for Value in Domain[Subject]:
        Assignment[Subject] = Value
        print ("Determined Subjects: ")
        for Step in Assignment:
            t, c = Assignment[Step]
            print(Subjects[Step], Times[t], Classes[c])
            
        if not Constraints(Subject, Value, Assignment):
            print("\n...Next Level...\n")
            result = CSP(Assignment)
            if result is not None:
                return result
        else:
            print("\n...Backtracking...\n")

    return None


Start = time.time()
if AC3():
    for Step in Domain:
        L = Domain[Step]
        print(Subjects[Step], end=" : ")
        for x in L:
            a,b = x
            print(Times[a], Classes[b], end=" , ")
        print("")
    print("\n")
    
    Solution = CSP({})
else:
    Solution = None
End = time.time()

if Solution:
    print("\nAC-3 CSP Solution:")
    for Step in Solution:
        t, c = Solution[Step]
        print(Subjects[Step], Times[t], Classes[c])
else:
    print("Failure")

print("\nTime Spent:")
print(End - Start)