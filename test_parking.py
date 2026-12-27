from parking import patking_fee , is_valid_code
def test_free_fee_136():
    assert patking_fee(1)==0
    assert patking_fee(2)==0
    assert patking_fee(3)!=0
    assert patking_fee(31)==30
    assert patking_fee(20)==30
    assert patking_fee(5)==18
    assert patking_fee(40)==30
test_free_fee_136()

def test_is_valid_136():
    assert is_valid_code("aaaaaaaa") is False
    assert is_valid_code("aaaaaaaaa") is False
    assert is_valid_code("aaaaaaaaaaaaa") is False
    assert is_valid_code("aaaaaaaaaaaaaa") is False
    assert is_valid_code("aaaaaaaaaaaaaaaaaaaa") is False
    assert is_valid_code("") is False

    
test_is_valid_136()

