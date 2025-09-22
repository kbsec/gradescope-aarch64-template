AUTOGRADER_FILES=autograder/setup.sh autograder/run_autograder autograder/run_tests.py autograder/compile.sh

autograder.zip: $(AUTOGRADER_FILES)
	cd autograder && zip -r ../autograder.zip . -x "tests/*"
