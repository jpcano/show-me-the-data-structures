
## Reasoning Behind Decisions:

The key data structure used to implement the LRU cache is Python's OrderedDict with a limited capacity. The reason behind using this built-in data structure is because it is efficient for all the operations our LRU uses. Furthermore it is internally implemented in C so it adds an extra boost in efficiency than an efficient Python implementation.

## Time Efficiency:

As per [documentation](https://docs.python.org/3/library/collections.html#collections.OrderedDict), all the set and get operations in the OrderedDict, like a normal dictionary or hashmap, are efficient $O(1)$. Notice that, inorder to keep the capacity of the LRU controlled, we use `pop` and `move to end` operations in the dictionary. Both operations are also efficient. So we can afirm that all the operations in our LRU cache have a time complexity of:

$O(1)$

## Space Efficiency:

As per [documentation](https://docs.python.org/3/library/collections.html#collections.OrderedDict), space efficiency of the OrderedDict is secondary. Being primary the time efficiency. So in this case it would be hard to precisely calculate the space efficiency of this data structure. 
