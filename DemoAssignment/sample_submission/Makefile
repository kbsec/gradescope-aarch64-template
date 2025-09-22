# Makefile for C/C++ projects with bin/src/inc structure
CC ?= gcc
CXX ?= g++
CFLAGS ?= -O2 -Wall -Wextra -std=c99
CXXFLAGS ?= -O2 -Wall -Wextra -std=c++17
LDFLAGS ?= -static

# Cross-compilation support
CROSS_COMPILE ?= aarch64-linux-gnu-
ifneq ($(CROSS_COMPILE),)
    CC := $(CROSS_COMPILE)gcc
    CXX := $(CROSS_COMPILE)g++
endif

# Directories
SRCDIR := src
INCDIR := inc
BINDIR := bin
OBJDIR := obj

# Output binary
TARGET ?= $(BINDIR)/main
OUT ?= $(TARGET)

# Source files
CSRCS := $(wildcard $(SRCDIR)/*.c)
CXXSRCS := $(wildcard $(SRCDIR)/*.cpp $(SRCDIR)/*.cc $(SRCDIR)/*.cxx)
COBJS := $(CSRCS:$(SRCDIR)/%.c=$(OBJDIR)/%.o)
CXXOBJS := $(CXXSRCS:$(SRCDIR)/%.cpp=$(OBJDIR)/%.o) \
           $(CXXSRCS:$(SRCDIR)/%.cc=$(OBJDIR)/%.o) \
           $(CXXSRCS:$(SRCDIR)/%.cxx=$(OBJDIR)/%.o)
OBJS := $(COBJS) $(CXXOBJS)

# Include directories
INCLUDES := -I$(INCDIR)

# Default target
.PHONY: all clean

all: $(TARGET)

# Create directories
$(BINDIR) $(OBJDIR):
	mkdir -p $@

# Link target
$(TARGET): $(OBJS) | $(BINDIR)
	$(if $(CXXSRCS),$(CXX),$(CC)) $(LDFLAGS) -o $@ $^

# Compile C sources
$(OBJDIR)/%.o: $(SRCDIR)/%.c | $(OBJDIR)
	$(CC) $(CFLAGS) $(INCLUDES) -c $< -o $@

# Compile C++ sources
$(OBJDIR)/%.o: $(SRCDIR)/%.cpp | $(OBJDIR)
	$(CXX) $(CXXFLAGS) $(INCLUDES) -c $< -o $@

$(OBJDIR)/%.o: $(SRCDIR)/%.cc | $(OBJDIR)
	$(CXX) $(CXXFLAGS) $(INCLUDES) -c $< -o $@

$(OBJDIR)/%.o: $(SRCDIR)/%.cxx | $(OBJDIR)
	$(CXX) $(CXXFLAGS) $(INCLUDES) -c $< -o $@

# Clean
clean:
	rm -rf $(OBJDIR) $(BINDIR)

# Package submission for Gradescope
submission.zip: $(CSRCS) $(CXXSRCS) Makefile
	zip -r submission.zip src inc Makefile