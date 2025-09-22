# DemoAssignment

A template assignment for Gradescope autograding with C/C++ cross-compilation for ARM64.

## Structure

- `autograder/` - Gradescope autograder files
- `sample_submission/` - Reference solution with instructor code
- `strip_solution.sh` - Creates student starter pack

## Usage

### For Instructors

1. Build autograder: `make autograder.zip`
2. Upload `autograder.zip` to Gradescope
3. Create student starter: `./strip_solution.sh`
4. Distribute `DemoAssignment.student/` to students

### For Students

1. Write code in `src/` directory
2. Build: `make`
3. Package submission: `make submission.zip`
4. Upload `submission.zip` to Gradescope

## Features

- Cross-compilation to ARM64 with QEMU emulation
- Python-based autograding with gradescope-utils
- Support for C and C++ projects
- Proper bin/src/inc directory structure
- Automatic solution stripping for student distribution

## Requirements

- gcc/g++ cross-compilers for aarch64
- QEMU user-mode emulation
- Python 3 with gradescope-utils