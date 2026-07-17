#!/bin/bash

show_identity() {

    echo "=== ALL-is Self Awareness ==="
    echo ""

    MODEL=$(system_profiler SPHardwareDataType | awk -F': ' '/Model Name/ {print $2}')
    CHIP=$(system_profiler SPHardwareDataType | awk -F': ' '/Chip/ {print $2}')
    MEMORY=$(system_profiler SPHardwareDataType | awk -F': ' '/Memory/ {print $2}')
    MACOS=$(sw_vers -productVersion)

    echo "Identity"
    echo "  Model       : $MODEL"
    echo "  Chip        : $CHIP"
    echo "  Memory      : $MEMORY"
    echo "  macOS       : $MACOS"
    echo ""
}

show_cpu() {

    CPU_CORES=$(sysctl -n hw.ncpu)
    PERF_CORES=$(sysctl -n hw.perflevel0.physicalcpu 2>/dev/null)
    EFF_CORES=$(sysctl -n hw.perflevel1.physicalcpu 2>/dev/null)

    echo "CPU"
    echo "  Total cores : $CPU_CORES"

    [ -n "$PERF_CORES" ] && echo "  Performance : $PERF_CORES"
    [ -n "$EFF_CORES" ] && echo "  Efficiency  : $EFF_CORES"

    echo ""
}

show_gpu() {

    GPU_CORES=$(system_profiler SPHardwareDataType | awk -F': ' '/Total Number of Cores/ {print $2}')

    echo "GPU"

    if [ -n "$GPU_CORES" ]; then
        echo "  GPU cores   : $GPU_CORES"
    else
        echo "  GPU cores   : Unknown"
    fi

    echo ""
}

main() {

    show_identity
    show_cpu
    show_gpu

}

main