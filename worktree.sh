#!/bin/bash

if [ -z "$1" ]; then
    echo "Usage: $0 <command> [arguments...]"
    echo "Commands:"
    echo "  add <branch-name>     Create new branch and worktree"
    echo "  close <worktree-name> Merge worktree branch into main and delete worktree"
    echo "  delete <worktree-name> Delete worktree without merging"
    exit 1
fi

COMMAND="$1"
shift

case "$COMMAND" in
    "add")
        if [ -z "$1" ]; then
            echo "Usage: $0 add <branch-name>"
            exit 1
        fi
        
        BRANCH_NAME="$1"
        
        # Create new git branch
        git branch "$BRANCH_NAME"
        
        if [ $? -eq 0 ]; then
            # If branch creation was successful, create worktree
            git worktree add "../$BRANCH_NAME" "$BRANCH_NAME"
        else
            echo "Failed to create branch '$BRANCH_NAME'"
            exit 1
        fi
        ;;
    
    "close")
        if [ -z "$1" ]; then
            echo "Usage: $0 close <worktree-name>"
            exit 1
        fi
        
        WORKTREE_NAME="$1"
        
        # Switch to main branch
        git checkout main
        
        if [ $? -ne 0 ]; then
            echo "Failed to switch to main branch"
            exit 1
        fi
        
        # Merge the worktree branch into main
        git merge "$WORKTREE_NAME"
        
        if [ $? -eq 0 ]; then
            echo "Successfully merged '$WORKTREE_NAME' into main"
            
            # Remove the worktree
            git worktree remove "../$WORKTREE_NAME"
            
            if [ $? -eq 0 ]; then
                # Delete the branch
                git branch -d "$WORKTREE_NAME"
                echo "Successfully deleted worktree and branch '$WORKTREE_NAME'"
            else
                echo "Failed to remove worktree '../$WORKTREE_NAME'"
                exit 1
            fi
        else
            echo "Failed to merge branch '$WORKTREE_NAME' into main"
            exit 1
        fi
        ;;
    
    "delete")
        if [ -z "$1" ]; then
            echo "Usage: $0 delete <worktree-name>"
            exit 1
        fi
        
        WORKTREE_NAME="$1"
        
        # Remove the worktree
        git worktree remove "../$WORKTREE_NAME"
        
        if [ $? -eq 0 ]; then
            # Delete the branch (force delete since it may not be merged)
            git branch -D "$WORKTREE_NAME"
            echo "Successfully deleted worktree and branch '$WORKTREE_NAME'"
        else
            echo "Failed to remove worktree '../$WORKTREE_NAME'"
            exit 1
        fi
        ;;
    
    *)
        echo "Unknown command: $COMMAND"
        echo "Available commands: add, close, delete"
        exit 1
        ;;
esac