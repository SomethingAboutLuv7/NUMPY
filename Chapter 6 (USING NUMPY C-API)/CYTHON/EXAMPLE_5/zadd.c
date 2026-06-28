
#include <stddef.h>

typedef struct {double real; double imag;} cdouble;
typedef struct {float real;  float imag;}  cfloat;

void zadd(cdouble *a, cdouble *b, cdouble *c, long n)
{
    while (n--) {
        c->real = a->real + b->real;
        c->imag = a->imag + b->imag;
        a++; b++; c++;
    }
}

void cadd(cfloat *a, cfloat *b, cfloat *c, long n)
{
    while (n--) {
        c->real = a->real + b->real;
        c->imag = a->imag + b->imag;
        a++; b++; c++;
    }
}

void dadd(double *a, double *b, double *c, long n)
{
    while (n--) { *c++ = *a++ + *b++; }
}

void sadd(float *a, float *b, float *c, long n)
{
    while (n--) { *c++ = *a++ + *b++; }
}

void dfilter2d(double *a, double *b, ssize_t *astrides, ssize_t *dims)
{
    ssize_t i, j, M, N, S0, S1;
    ssize_t r, c, rml, rpl, cpl, cml;

    M = dims[0]; N = dims[1];
    S0 = astrides[0]/sizeof(double);
    S1 = astrides[1]/sizeof(double);

    for (i = 1; i < M - 1; i++) {
        r = i*S0;
        rpl = r + S0;
        rml = r - S0;
        for (j = 1; j < N - 1; j++) {
            c = j*S1;
            cpl = j + S1;
            cml = j - S1;
            b[i*N + j] = a[r + c] +
                (a[rpl + c] + a[rml + c] +
                 a[r + cpl] + a[r + cml])*0.5 +
                (a[rpl + cpl] + a[rpl + cml] +
                 a[rml + cpl] + a[rml + cml])*0.25;
        }
    }
}
