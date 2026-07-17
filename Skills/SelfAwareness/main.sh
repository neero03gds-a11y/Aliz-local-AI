#!/bin/bash

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
COMMON_DIR="$(dirname "$SCRIPT_DIR")/Common"

source "$COMMON_DIR/utils.sh"

print_title "ALL-is Self Awareness"

bash "$SCRIPT_DIR/modules/hardware.sh"