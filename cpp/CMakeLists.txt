
cmake_minimum_required(VERSION 3.15)

project(SelectionSort LANGUAGES CXX)

# Standard C++
set(CMAKE_CXX_STANDARD 17)
set(CMAKE_CXX_STANDARD_REQUIRED ON)
set(CMAKE_CXX_EXTENSIONS OFF)

# Program wykonywalny
add_executable(SelectionSort main.cpp)

# Optymalizacja Release
if(MSVC)
    target_compile_options(SelectionSort PRIVATE /O2)
else()
    target_compile_options(SelectionSort PRIVATE -O2)
endif()
