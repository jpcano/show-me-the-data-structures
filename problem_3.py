import heapq
from collections import defaultdict, deque
from typing import Optional
import sys

# Huffman Tree Node
class HuffmanNode:
    """
    A class to represent a node in the Huffman Tree.

    Attributes:
    -----------
    char : Optional[str]
        The character stored in the node.
    freq : int
        The frequency of the character.
    left : Optional[HuffmanNode]
        The left child node.
    right : Optional[HuffmanNode]
        The right child node.
    """

    def __init__(self, char: Optional[str], freq: int) -> None:
        """
        Constructs all the necessary attributes for the HuffmanNode object.

        Parameters:
        -----------
        char : Optional[str]
            The character stored in the node.
        freq : int
            The frequency of the character.
        """
        self.char: Optional[str] = char
        self.freq: int = freq
        self.left: Optional['HuffmanNode'] = None
        self.right: Optional['HuffmanNode'] = None
    
    def set_left_child(self, other: 'HuffmanNode') -> None:
        """
        Set the left node to `other'

        Parameters:
        -----------
        other : HuffmanNode
            The node used as left of the current node 
        """
        self.left = other
    
    def has_left_child(self) -> bool:
        """
        Check if the current node has a left child

        Returns:
        --------
        bool
            True if the current node has a left child, otherwise return False
        """        
        return self.left is not None
    
    def get_left_child(self) -> Optional['HuffmanNode']:
        """
        Get the left child node of the current node

        Returns:
        --------
        Optional['HuffmanNode']
            The left child of the current node
        """            
        return self.left        

    def set_right_child(self, other: 'HuffmanNode') -> None:
        """
        Set the right node to `other'

        Parameters:
        -----------
        other : HuffmanNode
            The node used as right of the current node 
        """        
        self.right = other
    
    def has_right_child(self) -> bool:
        """
        Check if the current node has a right child

        Returns:
        --------
        bool
            True if the current node has a right child, otherwise return False
        """                
        return self.right is not None
    
    def get_right_child(self):
        """
        Get the right child node of the current node

        Returns:
        --------
        Optional['HuffmanNode']
            The right child of the current node
        """        
        return self.right

    def __lt__(self, other: 'HuffmanNode') -> bool:
        """
        Less-than comparison operator for HuffmanNode.

        Parameters:
        -----------
        other : HuffmanNode
            The other HuffmanNode to compare with.

        Returns:
        --------
        bool
            True if the frequency of this node is less than the other node, False otherwise.
        """
        return self.freq < other.freq
    
    def __le__(self, other: 'HuffmanNode') -> bool:
        """
        Less-equal- than comparison operator for HuffmanNode.

        Parameters:
        -----------
        other : HuffmanNode
            The other HuffmanNode to compare with.

        Returns:
        --------
        bool
            True if the frequency of this node is less or equal than the other node, False otherwise.
        """
        return self.freq <= other.freq
    
    def __repr__(self):
        level = 0
        q = deque()
        visit_order = list()
        node = self
        q.append( (node,level) )
        while (len(q) > 0):
            node, level = q.popleft()
            if node == None:
                visit_order.append((None, level))
                continue
            visit_order.append((node, level))
            if node.has_left_child():
                q.append((node.get_left_child(), level + 1))
            else:
                q.append((None, level + 1))

            if node.has_right_child():
                q.append((node.get_right_child(), level + 1))
            else:
                q.append((None, level + 1))

        s = "Huffman Tree\n"
        previous_level = -1
        for i in range(len(visit_order)):
            node, level = visit_order[i]
            label = (f"{node.freq}:{node.char if node.char else "None"}" if node else "<empty>")
            if level == previous_level:
                s += " | " + label
            else:
                s += "\n" + label
                previous_level = level
  
        return s


def calculate_frequencies(data: str) -> dict[str, int]:
    """
    Calculate the frequency of each character in the given data.

    Parameters:
    -----------
    data : str
        The input string for which frequencies are calculated.

    Returns:
    --------
    Dict[str, int]
        A dictionary with characters as keys and their frequencies as values.
    """
    d = defaultdict(int)
    for ch in data:
        d[ch] += 1
    return dict(d)

def build_huffman_tree(frequency: dict[str, int]) -> HuffmanNode:
    """
    Build the Huffman Tree based on the character frequencies.

    Parameters:
    -----------
    frequency : Dict[str, int]
        A dictionary with characters as keys and their frequencies as values.

    Returns:
    --------
    HuffmanNode
        The root node of the constructed Huffman Tree.
    """
    pq = []
    count = 0
    for char, freq in frequency.items():
        heapq.heappush(pq, (freq, count, HuffmanNode(char, freq)))
        count += 1
    while(len(pq) >= 2):
        (_, _, a) = heapq.heappop(pq)
        (_, _, b) = heapq.heappop(pq)
        freq = a.freq + b.freq
        node = HuffmanNode(None, freq)
        if a <= b:
            node.set_left_child(a)
            node.set_right_child(b)
        else:
            node.set_left_child(b)
            node.set_right_child(a)
        heapq.heappush(pq, (freq, count, node))
        count += 1
    (_, _, ret) =  heapq.heappop(pq)
    return ret

def generate_huffman_codes(node: Optional[HuffmanNode], code: str, huffman_codes: dict[str, str]) -> None:
    """
    Generate Huffman codes for each character by traversing the Huffman Tree.

    Parameters:
    -----------
    node : Optional[HuffmanNode]
        The current node in the Huffman Tree.
    code : str
        The current Huffman code being generated.
    huffman_codes : Dict[str, str]
        A dictionary to store the generated Huffman codes.
    """
    if node:
        if node.char:
            huffman_codes[node.char] = code
        else:
            if node.has_left_child():
                generate_huffman_codes(node.get_left_child(), code + "0", huffman_codes)
            if node.has_right_child():
                generate_huffman_codes(node.get_right_child(), code + "1", huffman_codes)

def huffman_encoding(data: str) -> tuple[str, Optional[HuffmanNode]]:
    """
    Encode the given data using Huffman coding.

    Parameters:
    -----------
    data : str
        The input string to be encoded.

    Returns:
    --------
    Tuple[str, Optional[HuffmanNode]]
        A tuple containing the encoded string and the root of the Huffman Tree.

    """
    frequencies = calculate_frequencies(data)
    if (len(frequencies) < 2):
        raise ValueError("At least two distinct characters must be proviced")
    
    huffman_tree = build_huffman_tree(frequencies)
    codes = dict()
    generate_huffman_codes(huffman_tree, "", codes)
    encoded_data = ""
    for ch in data:
        encoded_data += codes[ch]
    return (encoded_data, huffman_tree)

def huffman_decoding(encoded_data: str, tree: Optional[HuffmanNode]) -> str:
    """
    Decode the given encoded data using the Huffman Tree.

    Parameters:
    -----------
    encoded_data : str
        The encoded string to be decoded.
    tree : Optional[HuffmanNode]
        The root of the Huffman Tree used for decoding.

    Returns:
    --------
    str
        The decoded string.
    """
    if encoded_data == "":
        raise ValueError("A non empty string must be provided in order to decode")
    if encoded_data != "" and tree is None:
        raise ValueError('A Huffman tree must be proviced in order to decode')

    decoded_data = ""
    node = tree
    for b in encoded_data:
        node = node.get_left_child() if b == "0" else node.get_right_child()
        if node.char:
            decoded_data += node.char
            node = tree
    return decoded_data


# Main Function
if __name__ == "__main__":
    ###########################################################################
    # Test Case 1: Standard test case
    ###########################################################################    
    print("\nTest Case 1: Standard sentence")
    sentence = "Huffman coding is fun!"
    encoded_data, tree = huffman_encoding(sentence)
    print("Encoded:", encoded_data)
    decoded_data = huffman_decoding(encoded_data, tree)
    print("Decoded:", decoded_data)
    assert sentence == decoded_data
    
    ###########################################################################
    # Test Case 2: Compression happens
    ###########################################################################
    print("\nTest Case 2: Compression happens")
    a_great_sentence = "word"
    size_data = sys.getsizeof(a_great_sentence)
    print(f"The size of the data is: {size_data}")
    print(f"The content of the data is: {a_great_sentence}")

    encoded_data, tree = huffman_encoding(a_great_sentence)
    size_encoded = sys.getsizeof(int(encoded_data, base=2))
    print(f"The size of the encoded data is: {size_encoded}")
    print(f"The content of the encoded data is: {encoded_data}")

    decoded_data = huffman_decoding(encoded_data, tree)
    size_decoded = sys.getsizeof(decoded_data)
    print(f"The size of the decoded data is: {size_decoded}")
    print(f"The content of the encoded data is: {decoded_data}")

    assert size_encoded < size_data
    assert size_data == size_decoded

    ###########################################################################
    # Test Case 3: Corner cases
    ###########################################################################
    print("\nTest Case 3: Corner cases")

    def assert_encoding_exception(data):
        try:
            huffman_encoding(data)
        except ValueError:
            pass
        else:
            raise AssertionError("huffman_encoding function should have thrown exception")

    def assert_decoding_exception(data: str, tree: Optional['HuffmanNode']):
        try:
            huffman_decoding(data, tree)
        except ValueError:
            pass
        else:
            raise AssertionError("huffman_decoding function should have thrown exception")        

    # Empty string as well as data with only one unique character must raise a controlled
    # exception
    assert_encoding_exception("")    
    assert_encoding_exception("a")    
    assert_encoding_exception("aa")    
    
    # Empty string or not providing a Huffman tree must raise a controlled exception
    assert_decoding_exception("", None)
    assert_decoding_exception("010101011", None)

    # Testing the shortest possible string to encode that is composed of only two
    # distinct characters
    two_distinct_characters = "ab"
    encoded_data, tree = huffman_encoding(two_distinct_characters)
    decoded_data = huffman_decoding(encoded_data, tree)
    assert decoded_data == two_distinct_characters