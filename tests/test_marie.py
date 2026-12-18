from marie.assembler import assemble
from marie.cpu import Marie

def test_sum_to_n():
    cpu = Marie(assemble(open("marie/programs/sum_to_n.mas").read()), inputs=[5])
    cpu.run()
    assert cpu.outputs == [15]