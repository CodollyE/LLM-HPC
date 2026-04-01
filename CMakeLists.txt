cmake_minimum_required(VERSION 3.18)
project(vllm_cpp_server LANGUAGES CXX)

set(CMAKE_CXX_STANDARD 17)
set(CMAKE_BUILD_TYPE Release)

# You MUST set TENSORRT_ROOT to your TensorRT installation if it's not in standard system path.
if(NOT DEFINED TENSORRT_ROOT)
  message(WARNING "TENSORRT_ROOT not defined. Set -DTENSORRT_ROOT=/path/to/TensorRT when running cmake.")
endif()

# common include paths (adjust to your env)
set(TENSORRT_INCLUDE_DIR ${TENSORRT_ROOT}/include)
set(TENSORRT_LIB_DIR ${TENSORRT_ROOT}/lib)

include_directories(${TENSORRT_INCLUDE_DIR} include vendor)
link_directories(${TENSORRT_LIB_DIR})

add_executable(server
  src/server.cpp
  src/trt_engine.cpp
  src/tokenizer.cpp
  src/batcher.cpp
  src/utils.cpp
)

# Link TensorRT (nvinfer) and standard libs; adjust names if needed on your platform
target_link_libraries(server PRIVATE nvinfer nvinfer_plugin pthread dl)