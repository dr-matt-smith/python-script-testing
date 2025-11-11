# from
# https://towardsdatascience.com/side-by-side-comparison-of-strings-in-python-b9491ac858/

import difflib
import re

def tokenize(s):
    return re.split('\s+', s)

def untokenize(ts):
    return ' '.join(ts)

def remove_spaces(s):
    return s.replace(' ', '')

def insert_emojis(s):
    return s.replace('_', "\U0001f6ab")

# no entry sign
DIFF_CHAR = "\U0001f6ab"

def insert_emojis(s):
    s2 = s.replace('_', DIFF_CHAR)
    return s2
        
def equalize_strings(s1, s2):
    s1 = untokenize(s1)
    s2 = untokenize(s2)

    s1 = insert_emojis(s1)
    s2 = insert_emojis(s2)

    
    s1 = s1.replace('_', "\U0001f6ab")
    s2 = s2.replace('_', "\U0001f6ab")

    return equalize(s1, s2)

def equalize(s1, s2):
    l1 = tokenize(s1)
    l2 = tokenize(s2)
    res1 = []
    res2 = []
    prev = difflib.Match(0,0,0)
    for match in difflib.SequenceMatcher(a=l1, b=l2).get_matching_blocks():
        if (prev.a + prev.size != match.a):
            for i in range(prev.a + prev.size, match.a):
                res2 += ['_' * len(l1[i])]
            res1 += l1[prev.a + prev.size:match.a]
        if (prev.b + prev.size != match.b):
            for i in range(prev.b + prev.size, match.b):
                res1 += ['_' * len(l2[i])]
            res2 += l2[prev.b + prev.size:match.b]
        res1 += l1[match.a:match.a+match.size]
        res2 += l2[match.b:match.b+match.size]
        prev = match
    return untokenize(res1), untokenize(res2)

# import difflib
# import re

# def tokenize(s):
#     return re.split('\s+', s)
# def untokenize(ts):
#     return ' '.join(ts)
        
# def equalize(s1, s2):
#     l1 = tokenize(s1)
#     l2 = tokenize(s2)
#     res1 = []
#     res2 = []
#     prev = difflib.Match(0,0,0)
#     for match in difflib.SequenceMatcher(a=l1, b=l2).get_matching_blocks():
#         if (prev.a + prev.size != match.a):
#             for i in range(prev.a + prev.size, match.a):
#                 res2 += ['_' * len(l1[i])]
#             res1 += l1[prev.a + prev.size:match.a]
#         if (prev.b + prev.size != match.b):
#             for i in range(prev.b + prev.size, match.b):
#                 res1 += ['_' * len(l2[i])]
#             res2 += l2[prev.b + prev.size:match.b]
#         res1 += l1[match.a:match.a+match.size]
#         res2 += l2[match.b:match.b+match.size]
#         prev = match
#     return untokenize(res1), untokenize(res2)

def insert_newlines(string, every=64, window=10):
    result = []
    from_string = string
    while len(from_string) > 0:
        cut_off = every
        if len(from_string) > every:
            while (from_string[cut_off-1] != ' ') and (cut_off > (every-window)):
                cut_off -= 1
        else:
            cut_off = len(from_string)
        part = from_string[:cut_off]
        result += [part]
        from_string = from_string[cut_off:]
    return result

def show_comparison(s1, s2, width=40, margin=10, sidebyside=True, compact=False):
    s1, s2 = equalize(s1,s2)

    if sidebyside:
        s1 = insert_newlines(s1, width, margin)
        s2 = insert_newlines(s2, width, margin)
        if compact:
            for i in range(0, len(s1)):
                lft = re.sub(' +', ' ', s1[i].replace('_', '')).ljust(width)
                rgt = re.sub(' +', ' ', s2[i].replace('_', '')).ljust(width) 
                print(lft + ' | ' + rgt + ' | ')        
        else:
            for i in range(0, len(s1)):
                lft = s1[i].ljust(width)
                rgt = s2[i].ljust(width)
                print(lft + ' | ' + rgt + ' | ')
    else:
        print(s1)
        print(s2)
