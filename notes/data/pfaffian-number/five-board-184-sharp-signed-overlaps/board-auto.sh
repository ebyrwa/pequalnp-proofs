#!/bin/sh
set -eu
sourceid=$1
p=0
while [ "$p" -lt 120 ]; do
    ./Overlap184 "$sourceid" "$sourceid" "$p" 0 720 1 184
    p=$((p+1))
done
