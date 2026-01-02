from typing import Optional
from typing import List

class Node:
    """
    A class to represent a node in a linked list.

    Attributes:
    -----------
    value : int
        The value stored in the node.
    next : Optional[Node]
        The reference to the next node in the linked list.
    """

    def __init__(self, value: int) -> None:
        """
        Constructs all the necessary attributes for the Node object.

        Parameters:
        -----------
        value : int
            The value to be stored in the node.
        """
        self.value: int = value
        self.next: Optional[Node] = None

    def __repr__(self) -> str:
        """
        Return a string representation of the node.

        Returns:
        --------
        str
            A string representation of the node's value.
        """
        return str(self.value)


class LinkedList:
    """
    A class to represent a singly linked list.

    Attributes:
    -----------
    head : Optional[Node]
        The head node of the linked list.
    """

    def __init__(self) -> None:
        """
        Constructs all the necessary attributes for the LinkedList object.
        """
        self.head: Optional[Node] = None

    def __str__(self) -> str:
        """
        Return a string representation of the linked list.

        Returns:
        --------
        str
            A string representation of the linked list, with nodes separated by " -> ".
        """
        cur_head: Optional[Node] = self.head
        out_string: str = ""
        while cur_head:
            out_string += str(cur_head.value) + " -> "
            cur_head = cur_head.next
        return out_string

    def append(self, value: int) -> None:
        """
        Append a new node with the given value to the end of the linked list.

        Parameters:
        -----------
        value : int
            The value to be stored in the new node.
        """
        if self.head is None:
            self.head = Node(value)
            return

        node: Node = self.head
        while node.next:
            node = node.next

        node.next = Node(value)

    def size(self) -> int:
        """
        Calculate the size (number of nodes) of the linked list.

        Returns:
        --------
        int
            The number of nodes in the linked list.
        """
        size: int = 0
        node: Optional[Node] = self.head
        while node:
            size += 1
            node = node.next

        return size
    
    def __eq__(self, other):
        self_list = []
        node: Optional[Node] = self.head
        while node:
            self_list.append(node.value)
            node = node.next

        other_list = []
        node: Optional[Node] = other.head
        while node:
            other_list.append(node.value)
            node = node.next
        
        return self_list == other_list



def union(llist_1: LinkedList, llist_2: LinkedList) -> LinkedList:
    """
    Compute the union of two linked lists.

    Parameters:
    -----------
    llist_1 : LinkedList
        The first linked list.
    llist_2 : LinkedList
        The second linked list.

    Returns:
    --------
    LinkedList
        A new linked list containing all unique elements from both input linked lists.
    """
    # Use a set to store all unique elements
    s = set()
    
    node = llist_1.head
    while node:
        s.add(node.value)
        node = node.next
    
    node = llist_2.head
    while node:
        s.add(node.value)
        node = node.next

    ret = LinkedList()
    for e in s:
        ret.append(e)

    return ret
    

def intersection(llist_1: LinkedList, llist_2: LinkedList) -> LinkedList:
    """
    Compute the intersection of two linked lists.

    Parameters:
    -----------
    llist_1 : LinkedList
        The first linked list.
    llist_2 : LinkedList
        The second linked list.

    Returns:
    --------
    LinkedList
        A new linked list containing all elements that are present in both input linked lists.
    """
    # Use sets to find the intersection
    s1 = set()
    s2 = set()

    # Find the intersection of both sets
    node = llist_1.head
    while node:
        s1.add(node.value)
        node = node.next
    
    node = llist_2.head
    while node:
        s2.add(node.value)
        node = node.next

    # Create a new linked list to store the intersection
    ret = LinkedList()
    for e in s1.intersection(s2):
        ret.append(e)
    
    return ret


if __name__ == "__main__":
    def build_ll(element_list: List[int]) -> LinkedList:
        ll = LinkedList()
        for i in element_list:
            ll.append(i)
        return ll
    
    def assert_op(l1: List[int], l2: List[int], 
                  expected_union: List[int], expected_intersection: List[int],
                  case: int) -> None:
        linked_list_1 = build_ll(l1)
        linked_list_2 = build_ll(l2)
        expected_union_1 = build_ll(expected_union)
        expected_intersection_1 = build_ll(expected_intersection)
        
        print(f"Test Case {case}:")
        union_ll_1 = union(linked_list_1, linked_list_2)
        intersection_ll_1 = intersection(linked_list_1, linked_list_2)
        print("Union:", union_ll_1) 
        print("Intersection:", intersection_ll_1) 
        assert union_ll_1 == expected_union_1
        assert intersection_ll_1 == expected_intersection_1

    ###########################################################################
    ## Test case 1
    ###########################################################################
    assert_op([3, 2, 4, 35, 6, 65, 6, 4, 3, 21],
              [6, 32, 4, 9, 6, 1, 11, 21, 1],
              [32, 65, 2, 35, 3, 4, 6, 1, 9, 11, 21],
              [4, 21, 6],
              1)
    ###########################################################################
    ## Test case 2
    ###########################################################################
    assert_op([3, 2, 4, 35, 6, 65, 6, 4, 3, 23],
              [1, 7, 8, 9, 11, 21, 1],
              [65, 2, 35, 3, 4, 6, 1, 7, 8, 9, 11, 21, 23],
              [],
              2)

    ###########################################################################
    ## Test case 3
    ###########################################################################
    assert_op([], [1, 2, 3], [1, 2, 3], [], 3)
    
    ###########################################################################
    ## Test case 4
    ###########################################################################
    assert_op([], [], [], [], 4)