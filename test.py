import random, subprocess
rng = random.Random(7)
for start in [1,7,27,2**64,2**64-1,2**65-1,2**512-1]+[rng.getrandbits(b)|1 for b in range(63,2049,37)]:
    result = subprocess.run(['./collatz','number',str(start)],capture_output=True,text=True,check=True)
    n, steps, odd = start,0,0
    for row in result.stdout.splitlines()[1:]:
        target,bits,count = map(int,row.split(','))
        while steps<target:
            assert n>1
            odd+=n%2
            n=3*n+1 if n%2 else n//2
            steps+=1
        assert (steps,n.bit_length(),odd)==(target,bits,count)
    assert n==1
print('All reference cases passed')
