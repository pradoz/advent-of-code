cmake_minimum_required(VERSION 3.16)
project(aoc@YEAR@_day@DAY@ LANGUAGES CXX)

add_executable(solution main.cpp)
target_compile_features(solution PRIVATE cxx_std_17)
