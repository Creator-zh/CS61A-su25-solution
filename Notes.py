# notes for CS61A

# Week 3 lecture 1 Trees
def tree(label,branches=[]):
    for branch in branches:
        assert is_tree(branch)
    return [label] + list(branches)

def label(tree):
    return tree[0]

def branches(tree):
    return tree[1:]

def is_tree(tree):
    if type(tree) != list or len(tree)<1:
        return False
    for branch in branches(tree):
        if not is_tree(branch):
            return False
    return True

def is_leaf(tree):
    return not branches(tree)
# Examples for fib_tree
def fib_tree(n):
    if n<=1:
        return tree(n)
    else:
        left,right = fib_tree(n-2),fib_tree(n-1)
        return tree(label(left) + label(right),[left,right])
# Something about the leaves    
def count_leaves(tree):
    if is_leaf(tree):
        return 1
    else:
        return sum([count_leaves(b) for b in branches(tree)]) 

def leaves(tree):
    if  is_leaf(tree):
        return label(tree)
    else:
        return sum([leaves(b) for b in branches(tree)],[])
# Print trees
def print_tree(tree,indent=0):
    print(' ' * indent + str(label(tree)))
    for b in branches(tree):
        print_tree(b , indent + 1)

number = tree(3, [tree(4), tree(5, [tree(6)])])
haste =  tree('h',[tree('a',[tree('s'),
                             tree('t')]),
                   tree('e')])
# Find a way from the root to leaf
def print_sum_way(tree,sum_now):
    sum_now = sum_now + label(tree)
    if is_leaf(tree):
        print(sum_now)
    else:
        for b in branches(tree):
           print_sum_way(b,sum_now)

def count_paths(t,total):
    if label(t) == total:
        found = 1
    else:
        found = 0
    return found + sum(count_paths(b,total-label(t)) for b in branches(t))

# Week 3 Lecture 2 Mutability
    from datetime import date
    today = date(2025,8,11)
    time_s = date(2025,9,3)
    str(time_s - today)
    today.year
    today.month
# String 
'''
s = 'Hello'
s.upper() = 'HELLO'
s.lower() = 'hello'
s.swapcase = 'hELLO'
'''
# Change things

suits=['coin','string','myriad']
original_suits = suits
suits.pop() # 'myriad'
suits.remove('string')
suits # ['coin']
suits.append('cup')
suits.extend(['sword','club'])
suits #['coin','cup','sword','club']
suits[2] = 'spade'
suits[0:2] = {'heart','diamond'}
suits #['heart','diamond','spade','club']
original_suits # ['heart','diamond','spade','club']

# Iterators and Generators
zip
filter
map
reversed
#实现一个函数，判断s和反转后的s是否一样
def palindrone(s):
    # return s == reversed(s)  错误的，reversed是一个Iterator
    # return list(s) == list( reversed(s) ) #正确的  但不好
    return all ([a==b for a,b in zip(s,reversed(s))])

# Generators
def plus_minus(x):
    yield x
    yield -x
t = plus_minus(3)
next(t) #3
next(t) #-3

def countdown(k):
    if k>0:
        yield k
        yield from countdown(k-1)
        #=  for x in countdown(k-1): yield x

def partitions(n,m):
    if n > 0 and m > 0:
        if n==m:
            yield str(m)
        for p in partitions(n-m,m-1):
            yield p + '+' +str(m)
    yield from partitions(n,m-1)

#  Week 4 OOP
class Account:
    interest = 0.02
    def __init__(self, account_holder):
        self.holder = account_holder
        self.balance = 0
    def deposit(self, amount):
        self.balance = self.balance +amount
        return self.balance
    def withdraw(self,amount):
        if amount > self.balance:
            return "Impossible"
        self.balance = self.balance - amount
        return self.balance
    
class CheckingAccount(Account):
    interest = 0.04
    withdraw_fee = 1
    def withdraw(self, amount):
        return super().withdraw(amount + self.withdraw_fee)
        #return Account.withdraw(self, amount + self.withdraw_fee)

# Week 4 mutable trees
from tree import *
class Tree:
    """A tree is a label and a list of branches."""
    def __init__(self, label, branches=[]):
        self.label = label
        for branch in branches:
            assert isinstance(branch, Tree)
        self.branches = list(branches)

    def __repr__(self):
        if self.branches:
            branch_str = ', ' + repr(self.branches)
        else:
            branch_str = ''
        return 'Tree({0}{1})'.format(repr(self.label), branch_str)

    def __str__(self):
        return '\n'.join(self.indented())

    def indented(self):
        lines = []
        for b in self.branches:
            for line in b.indented():
                lines.append('  ' + line)
        return [str(self.label)] + lines

    def is_leaf(self):
        return not self.branches

def fib_tree(n):
    """A Fibonacci tree.

    >>> print(fib_tree(4))
    3
      1
        0
        1
      2
        1
        1
          0
          1
    """
    if n == 0 or n == 1:
        return Tree(n)
    else:
        left = fib_tree(n-2)
        right = fib_tree(n-1)
        fib_n = left.label + right.label
        return Tree(fib_n, [left, right])

def make_even(t):
    """Mutate t such that every odd label is made even by adding 1.

    >>> t1 = Tree(3, [Tree(4, [Tree(5), Tree(6)]), Tree(4, [Tree(5), Tree(5)])])
    >>> print(t1)
    3
      4
        5
        6
      4
        5
        5
    >>> make_even(t1)
    >>> print(t1)
    4
      4
        6
        6
      4
        6
        6
    """
    t.label += t.label % 2
    for b in t.branches:
        make_even(b)

def largest_of_subtree(t):
    """Mutate t such that the label of each node is the largest of all the labels in the subtree rooted at that node.

    >>> t1 = Tree(3, [Tree(4, [Tree(5), Tree(6)]), Tree(4, [Tree(5), Tree(5)])])
    >>> print(t1)
    3
      4
        5
        6
      4
        5
        5
    >>> largest_of_subtree(t1)
    >>> print(t1)
    6
      6
        5
        6
      5
        5
        5
    """
    for b in t.branches:
        largest_of_subtree(b)
    t.label = max([b.label for b in t.branches] + [t.label])

def keep_k_largest(t, k):
    """Mutate t such that each node has no more than k branches. Keep the k branches with the largest root labels.
    Assume the labels of t are unique.

    >>> t1 = Tree(3, [Tree(4, [Tree(5), Tree(6)]), Tree(7, [Tree(8), Tree(9)])])
    >>> print(t1)
    3
      4
        5
        6
      7
        8
        9
    >>> keep_k_largest(t1, 1)
    >>> print(t1)
    3
      7
        9
      
    """
    while len(t.branches) > k:
        smallest_branch = min(t.branches, key=lambda b: b.label)
        t.branches.remove(smallest_branch)
    for b in t.branches:
        keep_k_largest(b, k)
