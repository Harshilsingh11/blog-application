



def first_non_repeating_char(i: str):
    for ch in i:
        if i.count(ch) == 1:   
            return ch
    return None   

# Example
i = "aabbcdeff"
print(first_non_repeating_char(i))  
