cmake_minimum_required(VERSION 3.16)
project(advent_of_code LANGUAGES CXX)

set(CMAKE_CXX_STANDARD 20)
set(CMAKE_CXX_STANDARD_REQUIRED ON)
set(CMAKE_EXPORT_COMPILE_COMMANDS ON)
set(CMAKE_RUNTIME_OUTPUT_DIRECTORY "${CMAKE_BINARY_DIR}/bin")

file(GLOB day_projects CONFIGURE_DEPENDS
    "${CMAKE_CURRENT_SOURCE_DIR}/[0-9][0-9][0-9][0-9]/day*/cpp/CMakeLists.txt"
)
foreach(day_project IN LISTS day_projects)
    get_filename_component(day_directory "${day_project}" DIRECTORY)
    file(RELATIVE_PATH day_directory "${CMAKE_CURRENT_SOURCE_DIR}" "${day_directory}")
    add_subdirectory("${day_directory}")
endforeach()
