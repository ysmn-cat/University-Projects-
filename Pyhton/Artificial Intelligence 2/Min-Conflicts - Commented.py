import random
import time

Subjects = {1: 'Artificial Intelligence', 2: 'Data Base', 3: 'Operating Systems', 4: 'Data Structure'}
Times = {1: '8-10', 2: '10-12', 3: '14-16'}
Classes = {1: '105', 2: '206'}
Domain = {
    1: [(1,1), (1,2), (2,1), (2,2), (3,1), (3,2)],
    2: [(1,1), (1,2), (2,1), (2,2), (3,1), (3,2)],
    3: [(1,1), (1,2), (2,1), (2,2), (3,1), (3,2)],
    4: [(1,1), (1,2), (2,1), (2,2), (3,1), (3,2)]
}


# Constraint() but instead of returning True and False, it counts how many conflicts there are
def ConflictsCount(Subject, Value, Assignment):
    Count = 0
    t_new, c_new = Value

    if Subject == 1 and t_new == 1:
        Count += 1
    for Step in Assignment:
        t, c = Assignment[Step]
        if Subject != Step and t_new == t and c_new == c:
            Count += 1
    
    return Count


def MinConflicts(Assignment):
    # Choosing a random initial value for each variable from its domain
    for i in range(1,5):
            Assignment[i] = random.choice(Domain[i])


    while True:
        # If there is no variable with conflicts more than zero, return
        Finished = True
        for i in Assignment:
            if ConflictsCount(i, Assignment[i], Assignment) > 0:
                Finished = False
                break
        if Finished:
            break

        # Checking all variables and their conflict counts with the random value
        for i in range(1,5): 
            
            print("\nDetermined Subjects:")
            for Step in Assignment:
                t, c = Assignment[Step]
                print(Subjects[Step], Times[t], Classes[c])
            print("\n...Checking for: ", Subjects[i], end=" ")
            
            BestValue = Assignment[i]
            MinimumConflicts = ConflictsCount(i, Assignment[i], Assignment)
            
            t, c = BestValue
            print(Times[t], Classes[c])
            print("...Conflicts: ", MinimumConflicts)

            # Finding a better value by comparing all the values in the variables domain
            if MinimumConflicts > 0: 
                
                for x in Domain[i]:
                    Conflicts = ConflictsCount(i, x, Assignment)
                    if Conflicts < MinimumConflicts:
                        BestValue = x
                        MinimumConflicts = Conflicts
                Assignment[i] = BestValue
            print("...Checked")

    return Assignment


Start = time.time()
Solution = MinConflicts({})
End = time.time()

if Solution:
    print("\nMin-Conflicts Solution:")
    for Step in Solution:
        t, c = Solution[Step]
        print(Subjects[Step], Times[t], Classes[c])
else:
    print("Failure")

print ("\nTime Spent: ")
print(End - Start)