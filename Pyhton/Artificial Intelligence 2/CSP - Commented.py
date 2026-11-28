import time

Subjects = {1: 'Artificial Intelligence', 2: 'Data Base', 3: 'Operating Systems', 4: 'Data Structure'}
Times = {1: '8-10', 2: '10-12', 3: '14-16'}
Classes = {1: '105', 2: '206'}
Domain = [(1,1), (1,2), (2,1), (2,2), (3,1), (3,2)]


def Constraints(Subject, Value, Assignment):
    t_new, c_new = Value

    # Ai (Subject 1) can not take place at 8 am (Time 1)
    if Subject == 1 and t_new == 1:
        return True
    for Step in Assignment:
        t, c = Assignment[Step]
        # A subject can not take place at the same time AND in the same class with another subject
        if Subject != Step and t_new == t and c_new == c:
            return True

    return False


def CSP(Assignment):

    # If there are 4 elements in Assignment, that means we have 
    # a determinded time and class for all 4 of our subjects
    if len(Assignment) == 4:
        return Assignment

    # SelectUnassignedVariable()
    for Subject in range(1,5):
        if Subject not in Assignment:
            break

    # OrderDomainValues()
    for Value in Domain:
        Assignment[Subject] = Value
        print ("Determined Subjects: ")
        for Step in Assignment:
            t, c = Assignment[Step]
            print(Subjects[Step], Times[t], Classes[c])

        # Constraints()
        # Identical to Russel's pseudocode in the textbook
        if not Constraints(Subject, Value, Assignment):
            print("\n...Next Level...\n")
            result = CSP(Assignment)
            if result is not None:
                return result
        else:
            print("\n...Backtracking...\n")
            del Assignment[Subject]

    return None


Start = time.time()
Solution = CSP({})
End = time.time()

if Solution:
    print("\nBacktracking CSP Solution:")
    for Step in Solution:
        t, c = Solution[Step]
        print(Subjects[Step], Times[t], Classes[c])
else:
    print("Failure")

print("\nTime Spent:")
print(End - Start)