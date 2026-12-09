#!/bin/bash

# $1 ka matlab hai pehla argument jo hum script chalate waqt denge
FOLDER=$1

# Check karo ki user ne folder ka naam diya bhi hai ya nahi (-z = empty)
if [ -z "$FOLDER" ]; then
    echo "Please provide a folder path!"
    exit 1
fi

# -d check karta hai ki kya ye valid Directory (folder) hai
if [ -d "$FOLDER" ]; then
    echo "Success: '$FOLDER' exists!"
    exit 0
else
    echo "Error: '$FOLDER' is missing!"
    exit 1
fi

