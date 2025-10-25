#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Mini-Blockchain: Demonstration of a simple blockchain
Author: Student
Date: 2024
"""

from blockchain import Blockchain, Block
import time


def demonstrate_basic_blockchain():
    """
    Demonstrates basic blockchain functionality
    """
    print("DEMONSTRATION OF MINI-BLOCKCHAIN")
    print("=" * 50)
    
    # Create new blockchain
    print("1. Creating new blockchain...")
    blockchain = Blockchain(difficulty=2)  # Reduce difficulty for faster demo
    
    # Show genesis block
    print("\n2. Genesis block (first block):")
    print(blockchain.get_latest_block())
    
    # Add transactions
    print("\n3. Adding transactions...")
    blockchain.add_transaction("Alice", "Bob", 50.0, "Money transfer")
    blockchain.add_transaction("Bob", "Charlie", 25.0, "Service payment")
    blockchain.add_transaction("Charlie", "Alice", 10.0, "Debt repayment")
    
    print(f"Added {len(blockchain.pending_transactions)} transactions")
    
    # Mine block
    print("\n4. Mining block (Proof of Work)...")
    start_time = time.time()
    new_block = blockchain.mine_pending_transactions("Miner1")
    end_time = time.time()
    
    print(f"Block mined in {end_time - start_time:.2f} seconds")
    print(f"Nonce: {new_block.nonce}")
    print(f"Hash: {new_block.hash}")
    
    # Add more blocks
    print("\n5. Adding more transactions...")
    blockchain.add_transaction("Alice", "David", 30.0, "Product purchase")
    blockchain.add_transaction("David", "Bob", 15.0, "Work payment")
    
    start_time = time.time()
    blockchain.mine_pending_transactions("Miner2")
    end_time = time.time()
    
    print(f"Second block mined in {end_time - start_time:.2f} seconds")
    
    # Show entire blockchain
    print("\n6. Complete blockchain:")
    blockchain.print_chain()
    
    # Check validity
    print("\n7. Blockchain validity check:")
    is_valid = blockchain.is_chain_valid()
    print(f"Blockchain valid: {'YES' if is_valid else 'NO'}")
    
    # Show balances
    print("\n8. User balances:")
    addresses = ["Alice", "Bob", "Charlie", "David", "Miner1", "Miner2"]
    for address in addresses:
        balance = blockchain.get_balance(address)
        print(f"{address}: {balance:.2f} coins")
    
    return blockchain


def demonstrate_tampering():
    """
    Demonstrates that data changes break blockchain integrity
    """
    print("\n\nDEMONSTRATION OF TAMPERING PROTECTION")
    print("=" * 50)
    
    # Create blockchain
    blockchain = Blockchain(difficulty=1)
    
    # Add transactions and mine block
    blockchain.add_transaction("Alice", "Bob", 100.0, "Large transfer")
    blockchain.mine_pending_transactions("Miner")
    
    print("Blockchain before change:")
    print(f"Validity: {'Valid' if blockchain.is_chain_valid() else 'Invalid'}")
    
    # Try to change transaction
    print("\nAttempting to change transaction...")
    blockchain.chain[1].transactions[0]['amount'] = 1000.0  # Change amount
    
    print("Blockchain after change:")
    print(f"Validity: {'Valid' if blockchain.is_chain_valid() else 'Invalid'}")
    print("Change detected! Blockchain is protected from manipulation.")


def demonstrate_proof_of_work():
    """
    Demonstrates Proof of Work mechanism
    """
    print("\n\nDEMONSTRATION OF PROOF OF WORK")
    print("=" * 50)
    
    difficulties = [1, 2, 3, 4]
    
    for difficulty in difficulties:
        print(f"\nTesting difficulty: {difficulty} zeros")
        
        blockchain = Blockchain(difficulty=difficulty)
        blockchain.add_transaction("Test", "User", 1.0, "Test transaction")
        
        start_time = time.time()
        blockchain.mine_pending_transactions("TestMiner")
        end_time = time.time()
        
        block = blockchain.get_latest_block()
        print(f"Mining time: {end_time - start_time:.2f} seconds")
        print(f"Nonce: {block.nonce}")
        print(f"Hash: {block.hash}")
        print(f"Starts with zeros: {block.hash.startswith('0' * difficulty)}")


def demonstrate_chain_validation():
    """
    Demonstrates various blockchain validation scenarios
    """
    print("\n\nDEMONSTRATION OF CHAIN VALIDATION")
    print("=" * 50)
    
    # Create valid blockchain
    blockchain = Blockchain(difficulty=1)
    blockchain.add_transaction("A", "B", 10.0, "Transaction 1")
    blockchain.mine_pending_transactions("Miner1")
    blockchain.add_transaction("B", "C", 5.0, "Transaction 2")
    blockchain.mine_pending_transactions("Miner2")
    
    print("1. Valid blockchain:")
    print(f"Validity: {'Valid' if blockchain.is_chain_valid() else 'Invalid'}")
    
    # Break the chain
    print("\n2. Breaking the chain (changing previous block hash):")
    blockchain.chain[2].previous_hash = "fake_hash"
    print(f"Validity: {'Valid' if blockchain.is_chain_valid() else 'Invalid'}")
    
    # Restore validity
    blockchain.chain[2].previous_hash = blockchain.chain[1].hash
    print("\n3. Restoring validity:")
    print(f"Validity: {'Valid' if blockchain.is_chain_valid() else 'Invalid'}")


def main():
    """
    Main function to run all demonstrations
    """
    print("MINI-BLOCKCHAIN: DEMONSTRATION")
    print("=" * 60)
    print("This project demonstrates basic blockchain principles:")
    print("• Creating blocks with transactions")
    print("• Linking blocks in a chain")
    print("• Proof of Work consensus mechanism")
    print("• Blockchain integrity validation")
    print("• Protection from manipulation")
    print("=" * 60)
    
    try:
        # Main demonstration
        blockchain = demonstrate_basic_blockchain()
        
        # Tampering demonstration
        demonstrate_tampering()
        
        # Proof of Work demonstration
        demonstrate_proof_of_work()
        
        # Validation demonstration
        demonstrate_chain_validation()
        
        print("\n\nDEMONSTRATION COMPLETED!")
        print("=" * 60)
        print("All basic blockchain functions demonstrated successfully.")
        print("Blockchain is ready for use!")
        
    except Exception as e:
        print(f"\nError during execution: {e}")
        print("Check the code and try again.")


if __name__ == "__main__":
    main()
