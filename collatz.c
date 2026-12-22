#include <gmp.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>

typedef unsigned __int128 wide;
_Static_assert(sizeof(unsigned long)==8 && GMP_NUMB_BITS==64, "requires 64-bit GMP");
static double now(void) {
    struct timespec t;
    clock_gettime(CLOCK_MONOTONIC, &t);
    return t.tv_sec + t.tv_nsec * 1e-9;
}

int main(int argc, char **argv) {
    if (argc != 3) goto usage;
    mpz_t n, factor, tail;
    mpz_inits(n, factor, tail, NULL);
    if (!strcmp(argv[1],"number")) {
        if (mpz_set_str(n,argv[2],0) || mpz_sgn(n)<=0) goto usage;
    } else {
        char *end;
        unsigned long bits = strtoul(argv[2], &end, 10);
        if (*end || !bits || bits > 100000000) goto usage;
        if (!strcmp(argv[1],"ones")) {
            mpz_setbit(n,bits);
            mpz_sub_ui(n,n,1);
        } else if (!strcmp(argv[1],"random")) {
            gmp_randstate_t rng;
            gmp_randinit_mt(rng);
            gmp_randseed_ui(rng, 424242);
            mpz_urandomb(n,rng,bits);
            mpz_setbit(n,bits-1);
            mpz_setbit(n,0);
            gmp_randclear(rng);
        } else goto usage;
    }
    unsigned long steps=0, odd=0;
    wide powers[65]={1};
    for (int i=1;i<=64;i++) powers[i]=3*powers[i-1];
    double start=now();
    puts("steps,bits,odd_steps");
    printf("0,%zu,0\n",mpz_sizeinbase(n,2));
    // A positive high part guarantees no early hit of 1 before step 64.
    while (mpz_size(n)>1) {
        wide r=mpz_get_ui(n);
        unsigned k=0;
        for (int i=0;i<64;i++) {
            if (r&1) {r=3*r+1; k++;}
            r>>=1;
        }
        mpz_fdiv_q_2exp(n,n,64);
        if (k<=40) mpz_mul_ui(n,n,(unsigned long)powers[k]);
        else {
            mpz_import(factor,1,1,sizeof(wide),0,0,&powers[k]);
            mpz_mul(n,n,factor);
        }
        if (r>>64) {
            mpz_import(tail,1,1,sizeof(wide),0,0,&r);
            mpz_add(n,n,tail);
        } else mpz_add_ui(n,n,(unsigned long)r);
        steps+=64+k;
        odd+=k;
        printf("%lu,%zu,%lu\n",steps,mpz_sizeinbase(n,2),odd);
    }
    while (mpz_cmp_ui(n,1)>0) {
        if (mpz_odd_p(n)) {
            mpz_mul_ui(n,n,3);
            mpz_add_ui(n,n,1);
            odd++;
        } else mpz_fdiv_q_2exp(n,n,1);
        printf("%lu,%zu,%lu\n",++steps,mpz_sizeinbase(n,2),odd);
    }
    fprintf(stderr,"%s %s reached 1: steps=%lu odd=%lu seconds=%.4f\n",
            argv[1],argv[2],steps,odd,now()-start);
    mpz_clears(n,factor,tail,NULL);
    return 0;
usage:
    fprintf(stderr,"usage: %s random BITS | ones BITS | number N\n",argv[0]);
    return 2;
}
