import code_message

def test_encode_msg():
    test_dict = {'a': 'b', 'b': 'a'} 
    result = code_message.encode_msg("ab", test_dict)
    assert result == "ba" , "Encoding message failed"
    return
    
    