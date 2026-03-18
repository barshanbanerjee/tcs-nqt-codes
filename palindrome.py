instr = str(input())
rev = instr[::-1]
if len(instr)<2:
    print("False")
else :
    if instr == rev :
        print("True")
    else :
        print("False")