cmake_minimum_required(VERSION 3.24)
project(WinAndPythonEdition NONE)

# Original WinAnd: FORBID_PYTHON_SOURCES = ON
# Python Edition: FORBID_CPP_SOURCES = ON

message(WARNING
"C++ compiler detected! Replacing it with 4 GB of Python wheels..."
)