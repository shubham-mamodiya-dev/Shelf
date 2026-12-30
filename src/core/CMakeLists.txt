add_library(document_core STATIC)


target_include_directories(document_core
    PUBLIC
        ${CMAKE_CURRENT_SOURCE_DIR}
)

target_link_libraries(document_core
    PUBLIC common
)



