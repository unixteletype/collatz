"""Build temporary output-free variants of collatz.c and check both runs."""
from pathlib import Path
import os, subprocess, tempfile

# Odd-to-odd algorithm shared by https://github.com/imaami.
# Positive inputs only. Count the shifts that next_odd performs.
odd_loop = """
    unsigned long z=mpz_scan1(n,0);
    if (z) mpz_fdiv_q_2exp(n,n,z);
    steps=z;
    while (mpz_cmp_ui(n,1)) {
        mpz_mul_ui(n,n,3);
        mpz_add_ui(n,n,1);
        z=mpz_scan1(n,0);
        if (z) mpz_fdiv_q_2exp(n,n,z);
        steps+=1+z;
        odd++;
    }
"""
source = Path('collatz.c').read_text()
prefix = os.getenv('GMP_PREFIX','/opt/homebrew')
start = source.index('    puts(')
end = source.index('    fprintf(stderr', start)
block = source[source.index('    // A positive'):end].replace(
    'printf("%lu,%zu,%lu\\n",++steps,mpz_sizeinbase(n,2),odd);','steps++;')
block = '\n'.join(line for line in block.splitlines() if 'printf(' not in line)
with tempfile.TemporaryDirectory() as tmp:
    for name, loop in [('block',block),('imaami',odd_loop)]:
        code = source[:start]+loop+'\n    if (mpz_cmp_ui(n,1)) return 3;\n'+source[end:]
        subprocess.run(['cc','-O3','-march=native','-I'+prefix+'/include','-x','c','-',
                        '-L'+prefix+'/lib','-lgmp','-o',tmp+'/'+name],input=code,text=True,check=True)
    for kind, counts in [('random','steps=14454533 odd=4818071'),('ones','steps=26888562 odd=9628210')]:
        for name in ['block','imaami']:
            result=subprocess.run([tmp+'/'+name,kind,'2000000'],capture_output=True,text=True,check=True)
            print(name,result.stderr.strip(),flush=True)
            if counts+' ' not in result.stderr or result.stdout:
                raise RuntimeError('unexpected result')
