def generate_dict(shift=1):
    letters = "abcdefghijklmnopqrstuvwxyz"
    shift = shift%len(letters)
    letters_list = [ x for x in letters ]
    result = {}
    for i in range(len(letters)):
        x = letters[i]
        y = letters[i-shift]
        result[x] = y
    result[" "] = " "
    return result

def reverse_dict(mydict):
    decode_dict = {}
    for key in code_dict.keys():
        val = code_dict[key]
        decode_dict[val] = key

def encode_msg(msg, code_dict):
    # uncomment if you want to debug
    # print("translating msg:", msg)
    # print("using dictionary:")
    # print(code_dict)
    coded_msg = []
    for l in msg:
        coded_msg.append( code_dict[l] )
    return "".join(coded_msg) 

def decode_msg(msg, code_dict):
    decode_dict = {}
    for key in code_dict.keys():
        val = code_dict[key]
        decode_dict[val] = key
        return encode_msg(msg, decode_dict)

def get_message():
    print("\nEnter the message")
    valid_msg = False
    
    while not valid_msg:
        msg = input("> ")
        valid_msg = True

    return msg
    
        

def get_shift():
    print("\nWhat shift should be applied?\n (enter a integer value)")
    ans = None
    while type(ans) is not int :
        ans = input("> ")
        ans = int(ans)
    return ans

def select_mode(repeat=False):
    print("\nDo you want to...\n (1) encode a message\n (2) decode a message\n (q) quit")
    
    ans = ""
    while ans not in ["1", "2", "q"]:
        ans = input("> ")

    mode = None
    if ans == "1":
        mode="encode"
    elif ans == "2":
        mode="decode"
    elif ans == "q":
        mode="quit"
    
    return mode

def code_message(mode=None, shift=None, message=None):
    if mode is None:
        mode = select_mode()
    
    if mode=="quit":
        return False

    if shift is None:
        shift = get_shift()
    
    if message is None:
        message = get_message()

    code_dict = generate_dict(shift)
    
    if mode=="encode":
        result = encode_msg(message, code_dict)
    elif mode=="decode":
        result = decode_msg(message, code_dict)
    
    return result

def run_main_loop():
    repeat = True
    while repeat:
        result = code_message()
        if result == False:
            repeat = False
        else:
            print("\n______Result_____")
            print()
            print(f"'{result}'")
            print()
            input("Press enter to continue")
            
            
if __name__ == "__main__":
    run_main_loop()
    