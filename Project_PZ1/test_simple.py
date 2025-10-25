#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Simple test for the blockchain
"""

from blockchain import Blockchain

def test_basic_functionality():
    print("Testing basic blockchain functionality...")
    
    # Create blockchain
    blockchain = Blockchain(difficulty=1)
    print(f"Created blockchain with {len(blockchain.chain)} blocks")
    
    # Add transactions
    blockchain.add_transaction("Alice", "Bob", 10.0, "Test transfer")
    blockchain.add_transaction("Bob", "Charlie", 5.0, "Payment")
    
    print(f"Added {len(blockchain.pending_transactions)} pending transactions")
    
    # Mine block
    print("Mining block...")
    new_block = blockchain.mine_pending_transactions("TestMiner")
    print(f"Mined block with nonce: {new_block.nonce}")
    print(f"Block hash: {new_block.hash}")
    
    # Check validity
    is_valid = blockchain.is_chain_valid()
    print(f"Blockchain valid: {is_valid}")
    
    # Show balances
    print("\nBalances:")
    for user in ["Alice", "Bob", "Charlie", "TestMiner"]:
        balance = blockchain.get_balance(user)
        print(f"{user}: {balance}")
    
    print("\nTest completed successfully!")

if __name__ == "__main__":
    test_basic_functionality()
