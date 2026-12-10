PYTHON ?= python3
export PYTHONPATH := src

.PHONY: all test hello run debug clean
all: hello
hello:
	mkdir -p build
	$(PYTHON) -m asm8.cli asm examples/hello.asm -o build/hello.bin
run: hello
	$(PYTHON) -m asm8.cli run build/hello.bin
debug: hello
	$(PYTHON) -m asm8.cli debug build/hello.bin
test:
	$(PYTHON) -m unittest discover -s tests -v
clean:
	rm -rf build *.egg-info
