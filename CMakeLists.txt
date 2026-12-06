cmake_minimum_required(VERSION 3.16)
project(HUKOYEN VERSION 0.1.0 LANGUAGES CXX)

add_executable(hukoyen-status tools/status.cpp)
target_compile_features(hukoyen-status PRIVATE cxx_std_17)

if(MSVC)
    target_compile_options(hukoyen-status PRIVATE /W4 /WX)
else()
    target_compile_options(hukoyen-status PRIVATE -Wall -Wextra -Wpedantic -Werror)
endif()
