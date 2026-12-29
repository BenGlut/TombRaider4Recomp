# Tomb Raider: The Last Revelation (USA SLUS-00885, France SLES-02239): self-compile setup host on the kit framework.
# The game C comes from the player's own disc (psxrecomp_cli.py generate) and is never committed.
cmake_minimum_required(VERSION 3.20)
set(PSXRECOMP_ROOT "${CMAKE_CURRENT_SOURCE_DIR}/psxrecomp" CACHE PATH "Path to psxrecomp")
if(NOT EXISTS "${PSXRECOMP_ROOT}/runtime/runtime.cmake")
    message(FATAL_ERROR "psxrecomp is missing. Run: git submodule update --init --recursive")
endif()

project(Tomb_Raider_The_Last_Revelation LANGUAGES C CXX)

set(PSX_SETUP_WIZARD ON CACHE BOOL
    "First-run setup wizard + Generate & rebuild in the launcher" FORCE)
# Without this the launcher does not make an HD pack: the switch goes on and nothing happens. Every mod preparer of the game must do without
# window, OpenGL and main-thread services.
set(PSX_LAUNCHER_MOD_COMMIT_WORKER_SAFE ON CACHE BOOL
    "Run mod preparation on the launcher's worker, with progress" FORCE)
include("${PSXRECOMP_ROOT}/runtime/runtime.cmake")

# A program for players leaves out the engine's diagnostic recorders: they read the video memory back at each field and fill up to 600 MB (rule C50).
# Set after runtime.cmake, whose release mode wants every BIOS translated already, which a setup kit cannot have. For development: -DPSX_BUILD_MODE=quick.
if(NOT PSX_BUILD_MODE AND NOT PSX_DEBUG_TOOLS)
    set(PSX_BUILD_MODE release)
endif()

# One program per disc: the American one (game.toml) and the French one, whose config is named after its program, which is how the runtime finds it.
# They share the build folder, the settings and the saves folder (psxrecomp docs/config_schema.md, "Several programs in one set"). A player owns
# one disc: a program whose disc was not read is left out of the build. With no C at all, both stay, and the framework says what is missing.
file(GLOB _tr4_read "${CMAKE_CURRENT_SOURCE_DIR}/generated*/*_dispatch.c")
find_package(Python3 COMPONENTS Interpreter)
# tr4_program(<target> <program name> <config> <generated folder> <boot program> <setup name>)
function(tr4_program target exe config out boot title)
    if(PSXRECOMP_REQUIRE_GAME_C AND _tr4_read AND NOT EXISTS "${CMAKE_CURRENT_SOURCE_DIR}/${out}/${boot}_dispatch.c")
        message(STATUS "Tomb Raider 4: ${exe} is left out, its disc was not read")
        return()
    endif()
    # Code that the game loads later (overlays) is translated ahead of time when aot/overlays.json lists it.
    set(_overlays)
    if(EXISTS "${CMAKE_CURRENT_SOURCE_DIR}/aot/overlays.json" AND out STREQUAL "generated")
        set(_overlays GAME_OVERLAY_STATIC_C "${CMAKE_CURRENT_SOURCE_DIR}/generated/overlays_static.c")
    endif()
    psxrecomp_add_game_runtime(${target}
        PRELOADED_MODS_DIR "${CMAKE_CURRENT_SOURCE_DIR}/mods/preloaded"
        ENABLE_SETUP_WIZARD
        TCP_DEBUG_RELEASE       # opens no port by itself: only PSX_DEBUG_SERVER=1 or the TCP Debug Server mod, for the tests of a kit
        WINDOW_TITLE "${title}"
        EXE_NAME "${exe}"
        DEFAULT_GAME_CONFIG_PATH "${config}"
        MAX_PLAYERS 1
        APP_ICON "${CMAKE_CURRENT_SOURCE_DIR}/assets/psxrecomp.ico"
        # The overlay entry must stay before CODEGEN_SETUP_SOURCES (multi-value).
        ${_overlays}
        GEN_MARKER "${out}/${boot}_dispatch.c"
        GEN_FULL_GLOB "${out}/${boot}_full_*.c"
        CODEGEN_SETUP_SOURCES "${CMAKE_CURRENT_SOURCE_DIR}/codegen_setup.c"
    )
    # what codegen_setup.c has to know of this program
    target_compile_definitions(${target} PRIVATE "TR4_TITLE=\"${title}\"" "TR4_CONFIG=\"${config}\"" "TR4_TARGET=\"${target}\""
        "TR4_EXE=\"${exe}\"" "TR4_MARKER=\"${out}/${boot}_dispatch.c\"")
    # HD textures made from the player's disc (tr4.hd-textures): it runs tools/assets/tr4_hdpack.py with the Python that builds the game.
    target_sources(${target} PRIVATE "${CMAKE_CURRENT_SOURCE_DIR}/mods/plugins/tr4_hd_textures.cpp")
    target_compile_definitions(${target} PRIVATE "TR4_PYTHON=\"${Python3_EXECUTABLE}\"" "TR4_SOURCE_DIR=\"${CMAKE_CURRENT_SOURCE_DIR}\"")
    foreach(_cfg ${config} game_options.toml)
        add_custom_command(TARGET ${target} POST_BUILD
            COMMAND ${CMAKE_COMMAND} -E copy_if_different
                "${CMAKE_CURRENT_SOURCE_DIR}/${_cfg}" "$<TARGET_FILE_DIR:${target}>/${_cfg}"
            VERBATIM)
    endforeach()
endfunction()

# One line per disc.
tr4_program(psx-runtime Tomb_Raider_The_Last_Revelation game.toml generated SLUS_008.85 "Tomb Raider: The Last Revelation")
tr4_program(psx-runtime-france Tomb_Raider_The_Last_Revelation_France Tomb_Raider_The_Last_Revelation_France.game.toml generated-france SLES_022.39
    "Tomb Raider: La Revelation Finale")
