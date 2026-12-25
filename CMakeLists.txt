# test-english-animations: checks of the Manim scenes workspace (educationEnglish).
# The scenes live in a SIBLING repository (src-english-animations); the documentation in doc-english-animations.
# The original repository had NO tests ("No tests; nothing to build besides the videos"). The tests here are
# static smoke tests (syntax of the scene, shell syntax of render.sh, project metadata) that need no manim
# and no rendering, plus ONE optional test that imports the scene when manim is installed (skipped otherwise).
#
#   cmake -S test-english-animations -B build && ctest --test-dir build --output-on-failure
cmake_minimum_required(VERSION 3.22)
project(animations_tests VERSION 1.0.0 LANGUAGES NONE)

set(ANI_SRC_DIR "${CMAKE_CURRENT_SOURCE_DIR}/../src-english-animations" CACHE PATH
    "Path of the Animations scenes repository (src-english-animations)")
set(ANI_DOC_DIR "${CMAKE_CURRENT_SOURCE_DIR}/../doc-english-animations" CACHE PATH
    "Path of the Animations documentation repository (doc-english-animations)")
get_filename_component(ANI_SRC_DIR "${ANI_SRC_DIR}" ABSOLUTE BASE_DIR "${CMAKE_BINARY_DIR}")
get_filename_component(ANI_DOC_DIR "${ANI_DOC_DIR}" ABSOLUTE BASE_DIR "${CMAKE_BINARY_DIR}")
if(NOT EXISTS "${ANI_SRC_DIR}/educationEnglish/scenes/fibonacci.py")
  message(FATAL_ERROR
    "test-english-animations: the scenes (src-english-animations) were not found at '${ANI_SRC_DIR}'.\n"
    "Clone/place src-english-animations next to test-english-animations, or pass -DANI_SRC_DIR=/path/to/src-english-animations.")
endif()
if(NOT EXISTS "${ANI_DOC_DIR}/docs/manual")
  message(STATUS "test-english-animations: doc-english-animations not found at '${ANI_DOC_DIR}' (no test needs it).")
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
