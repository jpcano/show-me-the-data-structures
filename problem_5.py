import hashlib
from datetime import datetime, timezone, timedelta
from typing import List

class Block:
    """
    A class to represent a block in the blockchain.

    Attributes:
    -----------
    timestamp : datetime.datetime
        The timestamp when the block was created.
    data : str
        The data stored in the block.
    previous_hash : str
        The hash of the previous block in the chain.
    hash : str
        The hash of the current block.
    """

    def __init__(self, timestamp: datetime, data: str, previous_hash: str) -> None:
        """
        Constructs all the necessary attributes for the Block object.

        Parameters:
        -----------
        timestamp : datetime.datetime
            The timestamp when the block was created.
        data : str
            The data stored in the block.
        previous_hash : str
            The hash of the previous block in the chain.
        """
        self.timestamp: datetime = timestamp
        self.data: str = data
        self.previous_hash: str = previous_hash
        self.hash: str = self.calc_hash()

    def calc_hash(self) -> str:
        """
        Calculate the hash of the block using SHA-256.

        Returns:
        --------
        str
            The hash of the block.
        """
        sha = hashlib.sha256()
        hash_str = (str(self.timestamp) + str(self.data) + str(self.previous_hash)).encode('utf-8')
        sha.update(hash_str)
        return sha.hexdigest()

    def __repr__(self) -> str:
        """
        Return a string representation of the block.

        Returns:
        --------
        str
            A string representation of the block.
        """
        return (f"Block(\n"
                f"  Timestamp: {self.timestamp},\n"
                f"  Data: {self.data},\n"
                f"  Previous Hash: {self.previous_hash},\n"
                f"  Hash: {self.hash}\n"
                f")\n")

class Blockchain:
    """
    A class to represent a blockchain.

    Attributes:
    -----------
    chain : list[Block]
        The list of blocks in the blockchain.
    """

    def __init__(self) -> None:
        """
        Constructs all the necessary attributes for the Blockchain object.
        """
        self.chain: List[Block] = []
        self.create_genesis_block()

    def create_genesis_block(self) -> None:
        """
        Create the genesis block (the first block in the blockchain).
        """
        # Genesis block has no previous hash and empty data
        gen = Block(datetime.now(timezone.utc), "", "")
        self.chain.append(gen)

    def add_block(self, data: str) -> None:
        """
        Add a new block to the blockchain.

        Parameters:
        -----------
        data : str
            The data to be stored in the new block.
        """
        prev_block = self.chain[len(self.chain) - 1]
        block = Block(datetime.now(timezone.utc), data, prev_block.hash)
        self.chain.append(block)

    def __repr__(self) -> str:
        """
        Return a string representation of the blockchain.

        Returns:
        --------
        str
            A string representation of the blockchain.
        """
        chain_str = ""
        for block in self.chain:
            chain_str += str(block) + "\n"
        return chain_str

    def __iter__(self) -> iter:
        """
        Returns an iterable of the Blockchain class
        
        Returns:
        --------
        iter
            An iterable of the current Blockchain class
        """
        return iter(self.chain)

    def __len__(self) -> int:
        """
        Returns the lenght of the Blockchain
        
        Returns:
        --------
        int
            Lenght of the Blockchain
        """
        return len(self.chain)

    def __getitem__(self, index: int) -> Block:
        """
        Returns a specific Block in the Blockchain
        
        Parameters:
        -----------
        index : int
            The block's index in the Blockchain (0 is the genesis block)
        
        Returns:
        --------
        Block
            The Block with the specified index
        """
        return self.chain[index]

if __name__ == "__main__":
    # Test cases

    ###########################################################################
    # Test Case 1: Create a blockchain and add blocks
    ###########################################################################
    print("Test Case 1: Basic blockchain functionality")
    blockchain = Blockchain()
    blockchain.add_block("Block 1 Data")
    blockchain.add_block("Block 2 Data")
    blockchain.add_block("Block 3 Data")
    assert len(blockchain.chain) == 4 # this includes the genesis block
    print(blockchain)

    ###########################################################################
    # Test Case 2: Blocks contain correct data
    ###########################################################################
    print("Test Case 2: Blocks contain correct data")

    def is_gmt(dt: datetime) -> bool:
        """
        Helper function to verify that a datetime is of type Greenwich Green
        Time (GMT)
        
        :param dt: The datetime to validate
        :type dt: datetime
        :return: True if `dt` is GMT, False otherwise
        :rtype: bool
        """
        if dt.tzinfo is None:
            return False
        return dt.utcoffset() == timedelta(0)
    
    # Check that all the timestamps are Greenwich Mean Time (GMT)
    for b in blockchain:
        assert is_gmt(b.timestamp)

    # Check that a block's timestamps is always greater that the previous block's
    # timestamp
    for i in range(1, len(blockchain)):
        assert blockchain[i-1].timestamp < blockchain[i].timestamp

    ###########################################################################
    # Test Case 3: Initial empty Blockchain
    ###########################################################################
    print("Test Case 3: Initial empty Blockchain")
    empty = Blockchain()
    print(empty)
    assert len(empty) == 1 # it contains at least 1 because of the genesis block

    # Check that the genesis block contains correct info (no data and no previous hash)
    assert empty[0].data == ""
    assert empty[0].previous_hash == ""

    
