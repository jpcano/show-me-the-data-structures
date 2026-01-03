
## Reasoning Behind Decisions:

Implementing the encoding took most of the technical decisions. To store the frequency of each symbol in an efficient way, a python dictionary (hashmap) was used. To build, the Huffman tree, a Min-heap priority queue was used to efficiently keep track of the the nodes with the minimum frequency. In order to build the codes table, a recursive depth-first traversal of the tree was used and a hashmap was used to store the table. Finally we iterate over each symbol to encode and convert it to the code from the table.

The decoding part of the Huffman algorithm was simpler. A simple and efficient traversal of the huffman tree was used to find the decoded symbol.

## Time Efficiency:

### Encode

We can analize each one of the steps needed to encode data:

#### Compute frequency of symbols

We iterate over each one of the symbols provided and store them in a hashmap (Python dictionary). Therefore, the complexity is:

$O(s)$, where s is the number of total symbols in the message to compress.

#### Build Huffman Tree

As we use a Min heap priority queue, based on a binary heap, we know that the inserting and removing elements will take:

$O(logn)$

#### Building the code table

Because we need to iterate over each leaf on the Huffman tree we know that the time complexity will be:

$O(n)$

Then we insert the generated code in a hash map ($O(1)$)

#### Doing the actual code conversion

Finally we will iterate over each one of the symbols to encode and find the corresponding code in the table to substitute it. This clearly will take:

$O(n)$

### Decode

Clearly decoding requires only to traverse the Huffman tree, one step at a time, for each encoded symbol we find and therefore the time complexity will be:

$O(n)$

## Space Efficiency:

The space efficience is immune to the length of the data to encode. However it is proportional to the number of distinct symbols in the message. The distinct symbols are stored in the frequency hashmap and therefore it grows linearly with them $O(s)$.

Regarding the actual Huffman tree, we can easily see that the number of sibblings pairs on each node will grow linearly with the number of distinct symbols in the message and therefore its space will be linear $O(s)$

Finally the code table generation will have an space linearly proportional to the number of symbols encoded. So, again: $O(s)$
