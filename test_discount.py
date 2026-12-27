from parking import member_discount

def test_member_discount_136():
    assert member_discount(6)==10
    assert member_discount(5)==0
    assert member_discount(10)==10
    assert member_discount(2)==0
test_member_discount_136()
    