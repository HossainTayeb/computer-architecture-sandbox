from paging.paging import *

def test_paging():
    assert pages_needed(10000, 4096) == 3
    assert internal_fragmentation(10000, 4096) == 2288
    assert translate(9999, {0: 5, 1: 9, 2: 7}, 4096) == 30479