#!/bin/bash

if [ -z "$1" ]; then
    echo "Usage: $0 <branch-name>"
    exit 1
fi

BRANCH_NAME="$1"

# Create new git branch
git checkout -b "$BRANCH_NAME"

if [ $? -eq 0 ]; then
    # If branch creation was successful, create worktree
    git worktree add "../$BRANCH_NAME" "$BRANCH_NAME"
else
    echo "Failed to create branch '$BRANCH_NAME'"
    exit 1
fi