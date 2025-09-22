#!/usr/bin/env bash
# Creates a student copy of the assignment with solution blocks removed
# Usage: ./strip_solution.sh

ASSIGNMENT_DIR="$(basename "$(pwd)")"
STUDENT_DIR="${ASSIGNMENT_DIR}.student"

echo "[*] Creating student copy: $STUDENT_DIR"

# Remove any existing student copy
rm -rf "../$STUDENT_DIR"

# Create student directory and copy only necessary files
mkdir -p "../$STUDENT_DIR"

# Copy sample_submission directory structure to student copy
cp -r sample_submission/* "../$STUDENT_DIR/"

# Remove build artifacts from student copy
rm -rf "../$STUDENT_DIR/bin" "../$STUDENT_DIR/obj" "../$STUDENT_DIR"/*.zip

# Replace solution blocks with comment in all .c and .cpp files
find "../$STUDENT_DIR" -name "*.c" -o -name "*.cpp" -o -name "*.cc" -o -name "*.cxx" | \
    while read -r file; do
        sed '/\/\/ <solution>/,/\/\/ <\/solution>/{
            /\/\/ <solution>/c\
    // Your solution here!
            /\/\/ <\/solution>/d
            t skip
            d
            :skip
        }' "$file" > "$file.tmp" && mv "$file.tmp" "$file"
    done

echo "[*] Student copy created: ../$STUDENT_DIR"
echo "[*] Solution blocks replaced with '// Your solution here!' comment"
echo "[*] Build artifacts and autograder excluded from student copy"