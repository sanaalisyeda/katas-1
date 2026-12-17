def check_usernames(usernames):
    for username in usernames:
       if len(username) < 5 or len(username) > 20:
           return False
       for char in username:
           if not (char.islower() or char.isdigit or char == "_"):
                return False
    return True
        
    
    




def test_returns_true_if_username_less_than_5_characters():
    assert check_usernames("san5") == False
def test_returns_true_if_all_usernames_more_than_5_characters_and_less_than_20_characters():
    assert check_usernames(["dave_92", "sanasyeda_5"]) == True
def test_returns_false_if_username_more_than_20_characters():
    assert check_usernames("freelancersamsyed591214") == False
def test_returns_true_if_character_in_username_is_lowercase():
    assert check_usernames("lower3") == False