cmake_minimum_required(VERSION 3.24)

project(Shelf
    VERSION 0.0.1
    LANGUAGES CXX
    DESCRIPTION "Shelf is a feature rich document reader that supports multiple
    file formats and comes with AI integration."
)


set(CMAKE_CXX_STANDARD 23)
set(CMAKE_CXX_STANDARD_REQUIRED ON)
set(CMAKE_CXX_EXTENSIONS OFF)

set(CMAKE_AUTOMOC ON)


# find_package(Qt6 REQUIRED COMPONENTS
#     Core
#     Gui
#     Quick
#     Qml
# )
#
# qt_standard_project_setup()

add_subdirectory(src/document_core)
add_subdirectory(src/common)


# include(CTest)
#
# if(BUILD_TESTING)
#   add_subdirectory(tests)
# endif()
