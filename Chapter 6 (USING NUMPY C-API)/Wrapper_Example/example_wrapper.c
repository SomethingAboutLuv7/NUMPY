#include <Python.h>
#include <numpy/arrayobject.h>

static PyObject *
example_wrapper(PyObject *dummy, PyObject *args)
{
    PyObject *arg1 = NULL, *arg2 = NULL, *out = NULL;
    PyObject *arr1 = NULL, *arr2 = NULL, *oarr = NULL;

    if (!PyArg_ParseTuple(args, "OOO", &arg1, &arg2, &out))
        return NULL;

    arr1 = PyArray_FROM_OTF(arg1, NPY_DOUBLE, NPY_ARRAY_IN_ARRAY);
    if (arr1 == NULL) return NULL;

    arr2 = PyArray_FROM_OTF(arg2, NPY_DOUBLE, NPY_ARRAY_IN_ARRAY);
    if (arr2 == NULL) goto fail;

#if NPY_API_VERSION >= 0x0000000c
    oarr = PyArray_FROM_OTF(out, NPY_DOUBLE, NPY_ARRAY_INOUT_ARRAY2);
#else
    oarr = PyArray_FROM_OTF(out, NPY_DOUBLE, NPY_ARRAY_INOUT_ARRAY);
#endif
    if (oarr == NULL) goto fail;

    int nd         = PyArray_NDIM(arr1);
    npy_intp *dims = PyArray_DIMS(arr1);
    double *d1     = (double *)PyArray_DATA(arr1);
    double *d2     = (double *)PyArray_DATA(arr2);
    double *dout   = (double *)PyArray_DATA(oarr);

    npy_intp total = 1;
    for (int i = 0; i < nd; i++) total *= dims[i];
    for (npy_intp i = 0; i < total; i++)
        dout[i] = d1[i] + d2[i];

    Py_DECREF(arr1);
    Py_DECREF(arr2);
#if NPY_API_VERSION >= 0x0000000c
    PyArray_ResolveWritebackIfCopy(oarr);
#endif
    Py_DECREF(oarr);
    Py_RETURN_NONE;

fail:
    Py_XDECREF(arr1);
    Py_XDECREF(arr2);
#if NPY_API_VERSION >= 0x0000000c
    PyArray_DiscardWritebackIfCopy(oarr);
#endif
    Py_XDECREF(oarr);
    return NULL;
}

static PyMethodDef ExampleMethods[] = {
    {"example_wrapper", example_wrapper, METH_VARARGS, "Add two arrays into out."},
    {NULL, NULL, 0, NULL}
};

static struct PyModuleDef moduledef = {
    PyModuleDef_HEAD_INIT, "example", NULL, -1, ExampleMethods
};

PyMODINIT_FUNC PyInit_example(void) {
    import_array();
    return PyModule_Create(&moduledef);
}
