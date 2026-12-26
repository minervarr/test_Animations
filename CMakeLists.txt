# test_EnglishAnimations: checks of the Manim scenes workspace (educationEnglish).
# The scenes live in a SIBLING repository (src_EnglishAnimations); the documentation in doc_EnglishAnimations.
# The original repository had NO tests ("No tests; nothing to build besides the videos"). The tests here are
# static smoke tests (syntax of the scene, shell syntax of render.sh, project metadata) that need no manim
# and no rendering, plus ONE optional test that imports the scene when manim is installed (skipped otherwise).
#
#   cmake -S test_EnglishAnimations -B build && ctest --test-dir build --output-on-failure
cmake_minimum_required(VERSION 3.22)
project(animations_tests VERSION 1.0.0 LANGUAGES NONE)

set(ANI_SRC_DIR "${CMAKE_CURRENT_SOURCE_DIR}/../src_EnglishAnimations" CACHE PATH
    "Path of the Animations scenes repository (src_EnglishAnimations)")
set(ANI_DOC_DIR "${CMAKE_CURRENT_SOURCE_DIR}/../doc_EnglishAnimations" CACHE PATH
    "Path of the Animations documentation repository (doc_EnglishAnimations)")
get_filename_component(ANI_SRC_DIR "${ANI_SRC_DIR}" ABSOLUTE BASE_DIR "${CMAKE_BINARY_DIR}")
get_filename_component(ANI_DOC_DIR "${ANI_DOC_DIR}" ABSOLUTE BASE_DIR "${CMAKE_BINARY_DIR}")
if(NOT EXISTS "${ANI_SRC_DIR}/educationEnglish/scenes/fibonacci.py")
  message(FATAL_ERROR
    "test_EnglishAnimations: the scenes (src_EnglishAnimations) were not found at '${ANI_SRC_DIR}'.\n"
    "Clone/place src_EnglishAnimations next to test_EnglishAnimations, or pass -DANI_SRC_DIR=/path/to/src_EnglishAnimations.")
endif()
if(NOT EXISTS "${ANI_DOC_DIR}/docs/manual")
  message(STATUS "test_EnglishAnimations: doc_EnglishAnimations not found at '${ANI_DOC_DIR}' (no test needs it).")
endif()

find_package(Python3 REQUIRED COMPONENTS Interpreter)
enable_testing()

add_test(NAME animations_static
         COMMAND ${Python3_EXECUTABLE} -B ${CMAKE_CURRENT_SOURCE_DIR}/tests/static_check.py "${ANI_SRC_DIR}")

# Optional: needs manim in Python3_EXECUTABLE (e.g. a `uv sync` venv: -DPython3_EXECUTABLE=.../.venv/bin/python).
add_test(NAME animations_import_scene
         COMMAND ${Python3_EXECUTABLE} -B ${CMAKE_CURRENT_SOURCE_DIR}/tests/import_scene.py "${ANI_SRC_DIR}")
set_tests_properties(animations_import_scene PROPERTIES SKIP_RETURN_CODE 77)

# Behavior of render.sh with a fake `uv` (needs bash/xargs only): argument checks and the manim command line.
add_test(NAME animations_render_script
         COMMAND ${Python3_EXECUTABLE} -B ${CMAKE_CURRENT_SOURCE_DIR}/tests/render_sh.py
                 "${ANI_SRC_DIR}" "${CMAKE_CURRENT_BINARY_DIR}/render_fake")
