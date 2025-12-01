from aocd import get_puzzle


import cocotb
from cocotb.clock import Clock
from cocotb.triggers import RisingEdge, RisingEdge, Timer


@cocotb.test()
async def dial_test_examples(dut):
    puzzle = get_puzzle(day=1, year=2025)
    clock = Clock(dut.clock, 10)
    cocotb.start_soon(clock.start())
    dut.reset.value = 1
    await RisingEdge(dut.clock)
    dut.reset.value = 0

    for example in puzzle.examples:
        lines = example.input_data.split("\n")
        answer = example.answer_a
        for line in lines: 
            dut.direction.value = (line[0] == "R")
            dut.turn.value = int(line[1:])
            await RisingEdge(dut.clock)
        assert dut.amount_zeros.value, answer

@cocotb.test()
async def dial_test_arbitrary(dut):
    clock = Clock(dut.clock, 10)
    cocotb.start_soon(clock.start())
    dut.reset.value = 1
    await RisingEdge(dut.clock)
    dut.reset.value = 0

    lines = ["L600", "R52"]
    for line in lines: 
        dut.direction.value = (line[0] == "R")
        dut.turn.value = int(line[1:])
        await RisingEdge(dut.clock)
    await RisingEdge(dut.clock)

@cocotb.test()
async def dial_challenge(dut):
    puzzle = get_puzzle(day=1, year=2025)
    clock = Clock(dut.clock, 10)
    cocotb.start_soon(clock.start())
    dut.reset.value = 1
    await RisingEdge(dut.clock)
    dut.reset.value = 0

    lines = puzzle.input_data.split("\n")
    for line in lines: 
        dut.direction.value = (line[0] == "R")
        dut.turn.value = int(line[1:])
        await RisingEdge(dut.clock)
    await RisingEdge(dut.clock)
    print(dut.amount_zeros.value)
