## Reasoning Behind Decisions:

The blockchain is implemented using linked list composed of transaction blocks. The linked list data structure is based on a Python built-in list. To easlily traverse the blockchain, we implemented the dunder methods __iter__, __len__ and __getitem__.

## Time Efficiency:

In the worst sceneario calculating the lenght or traversing the blockchain to a particular block is linear with the number of blocks: $O(B)$

Creating a block can be considered constant time complexity because the SHA256 hash and retrieving the current datetime are constant: $O(1)$

## Space Efficiency:

Because the blockchain is implemented with a linked list the space efficiency is linear with the number of blocks in the blockchain: $O(B)$
