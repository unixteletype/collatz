"""Certify entire residue classes by testing their smallest positive member."""
depth = 20
# At depth d, represent n = a + q*2**d, T**d(n) = b + q*c.
live = [(1,1,1)]
for d in range(1,depth+1):
    pending = []
    for a,b,c in live:
        for x,y in ((a,b),(a+(1<<(d-1)),b+c)):
            z,slope = ((3*y+1)//2,3*c) if y%2 else (y//2,c)
            if z >= x or slope >= (1<<d):
                pending.append((x,z,slope))
    live = pending
    print(d, (1<<d)-len(live), 'of',1<<d,'classes certified')
if depth <= 20:
    survivors = {a for a,_,_ in live}
    for a in range(1, (1<<depth)+1):
        n=a
        for _ in range(depth):
            n=(3*n+1)//2 if n%2 else n//2
            if n<a: break
        else:
            assert a in survivors
