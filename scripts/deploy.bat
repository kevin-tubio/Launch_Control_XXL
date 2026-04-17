#!/bin/zsh

SOURCE_DIR="$1"
TARGET_DIR="$2"

echo "Removing target directory if it exists..."
rm -rf "$TARGET_DIR"

echo "Recreating target directory..."
mkdir -p "$TARGET_DIR"

echo "Copying contents from $SOURCE_DIR to $TARGET_DIR..."
cp -R "$SOURCE_DIR/" "$TARGET_DIR/"

echo "Done."
