GMP_PREFIX ?= /opt/homebrew
collatz: collatz.c
	$(CC) -O3 -march=native -Wall -Wextra -I$(GMP_PREFIX)/include $< -L$(GMP_PREFIX)/lib -lgmp -o $@
