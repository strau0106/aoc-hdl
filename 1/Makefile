SIM ?= verilator
TOPLEVEL_LANG ?= verilog

VERILOG_SOURCES += $(PWD)/dial.sv

COCOTB_TOPLEVEL = dial

COCOTB_TEST_MODULES = test_dial

include $(shell cocotb-config --makefiles)/Makefile.sim
