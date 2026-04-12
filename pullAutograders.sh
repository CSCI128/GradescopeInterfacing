#!/bin/bash

# USAGE:
#   ./pullAutograders.sh <Studio Name>
#   i.e.:   ./pullAutograders.sh Studio1

STUDIO_NAME=$1
REPO_NAME="PublicAutograders"
TARGET_DIR="Studios"    # This will also be updated to reflect pulling Assessments or Readings eventually

echo "Downloading $STUDIO_NAME..."

curl -L "https://github.com/CSCI128/${REPO_NAME}/tarball/main" | \
tar -xz -C "$TARGET_DIR" --strip-components=2 "*/${STUDIO_NAME}/"

if [ -d "$TARGET_DIR/$STUDIO_NAME" ]; then
    echo "Success! Contents of $STUDIO_NAME:"
    ls -F "$TARGET_DIR/$STUDIO_NAME"
else
    echo "Error: Could not find folder '$STUDIO_NAME' in the repository."
fi