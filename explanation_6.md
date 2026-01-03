## Union Function

### Reasoning Behind Decisions:

We used Python's built-in set data structure as an efficient bag to collect all the distinct elements on each one of the lists. This datastructure's complexity is characterized in the following [official documentation](https://wiki.python.org/moin/TimeComplexity).

### Time Efficiency:

Since inserting a value on a set is $O(1)$ on average, and we are inserting all the elements from list 1 and list 2 we expect a time efficiency of $O(N1+N2)$. Later, to buld the resulting union list we iterate over each element in the set and therefore the total time of this iteration has to be added to the time of insertion, resulting in the following final complexity:

$2*O(N1+N1)$

### Space Efficiency:

The main two storage operations are: building the set and building the return linked list. Therefore the space compelexity will be:

$2*O(N1+N1)$

## Intersection Function

### Reasoning Behind Decisions:

To compute the insersection of two lists we are using two Python sets, one for each linked list. The we use the built in intersection method in the Set class.

### Time Efficiency:

Building the sets takes $O(N1+N2)$. Then we need to compute the insersection that has a worst case complexity of $O(N1*N2)$. Finally we need to buld the linked list containing the intersection. In general terms the intersection computation will dominate the rest of the operations and therefore we can safely conclude that the time complexity will be:

$O(N1*N2)$


### Space Efficiency:

In terms of space, the worst scenario happens when the intersection is equal to the any of the two lists and in that case we know that the space required will be:

$O(N+N+N)=O(3N)$
