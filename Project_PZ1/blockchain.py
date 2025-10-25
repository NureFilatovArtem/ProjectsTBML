import hashlib
import json
from datetime import datetime
from typing import List, Dict, Any


class Block:
    """
    Клас Block представляє окремий блок у блокчейні.
    Кожен блок містить транзакції, хеш попереднього блоку та мітку часу.
    """
    
    def __init__(self, index: int, transactions: List[Dict[str, Any]], previous_hash: str, nonce: int = 0):
        """
        Ініціалізація блоку
        
        Args:
            index: Індекс блоку в ланцюжку
            transactions: Список транзакцій у блоці
            previous_hash: Хеш попереднього блоку
            nonce: Число для Proof of Work
        """
        self.index = index
        self.timestamp = datetime.now().isoformat()
        self.transactions = transactions
        self.previous_hash = previous_hash
        self.nonce = nonce
        self.hash = self.calculate_hash()
    
    def calculate_hash(self) -> str:
        """
        Обчислює хеш блоку на основі всіх його атрибутів
        
        Returns:
            SHA256 хеш блоку у шістнадцятковому форматі
        """
        # Створюємо рядок з усіх атрибутів блоку
        block_string = f"{self.index}{self.timestamp}{json.dumps(self.transactions, sort_keys=True)}{self.previous_hash}{self.nonce}"
        
        # Обчислюємо SHA256 хеш
        return hashlib.sha256(block_string.encode()).hexdigest()
    
    def mine_block(self, difficulty: int) -> None:
        """
        Добуває блок, знаходячи nonce, щоб хеш починався з заданої кількості нулів
        
        Args:
            difficulty: Кількість нулів, з яких повинен починатися хеш
        """
        target = "0" * difficulty
        
        while self.hash[:difficulty] != target:
            self.nonce += 1
            self.hash = self.calculate_hash()
    
    def to_dict(self) -> Dict[str, Any]:
        """
        Перетворює блок у словник для серіалізації
        
        Returns:
            Словник з усіма атрибутами блоку
        """
        return {
            'index': self.index,
            'timestamp': self.timestamp,
            'transactions': self.transactions,
            'previous_hash': self.previous_hash,
            'nonce': self.nonce,
            'hash': self.hash
        }
    
    def __str__(self) -> str:
        """
        Повертає рядкове представлення блоку
        
        Returns:
            Форматований рядок з інформацією про блок
        """
        return f"Block {self.index}:\n" \
               f"  Hash: {self.hash}\n" \
               f"  Previous Hash: {self.previous_hash}\n" \
               f"  Timestamp: {self.timestamp}\n" \
               f"  Nonce: {self.nonce}\n" \
               f"  Transactions: {len(self.transactions)}"


class Blockchain:
    """
    Клас Blockchain представляє ланцюжок блоків з механізмами валідації та консенсусу.
    """
    
    def __init__(self, difficulty: int = 4):
        """
        Ініціалізація блокчейну
        
        Args:
            difficulty: Складність Proof of Work (кількість нулів у хеші)
        """
        self.chain: List[Block] = []
        self.difficulty = difficulty
        self.pending_transactions: List[Dict[str, Any]] = []
        self.mining_reward = 100  # Нагорода за майнінг
        
        # Створюємо генезис-блок
        self.create_genesis_block()
    
    def create_genesis_block(self) -> None:
        """
        Створює перший блок (генезис-блок) у блокчейні
        """
        genesis_transactions = [{
            'from': 'Genesis',
            'to': 'System',
            'amount': 0,
            'description': 'Genesis block - початковий блок блокчейну'
        }]
        
        genesis_block = Block(0, genesis_transactions, "0", 0)
        self.chain.append(genesis_block)
    
    def get_latest_block(self) -> Block:
        """
        Повертає останній блок у ланцюжку
        
        Returns:
            Останній блок у блокчейні
        """
        return self.chain[-1]
    
    def add_transaction(self, sender: str, recipient: str, amount: float, description: str = "") -> None:
        """
        Додає транзакцію до списку очікуючих транзакцій
        
        Args:
            sender: Відправник
            recipient: Отримувач
            amount: Сума
            description: Опис транзакції
        """
        transaction = {
            'from': sender,
            'to': recipient,
            'amount': amount,
            'description': description,
            'timestamp': datetime.now().isoformat()
        }
        self.pending_transactions.append(transaction)
    
    def mine_pending_transactions(self, mining_reward_address: str) -> Block:
        """
        Добуває новий блок з очікуючими транзакціями
        
        Args:
            mining_reward_address: Адреса для отримання нагороди за майнінг
            
        Returns:
            Новий добутий блок
        """
        # Додаємо нагороду за майнінг
        reward_transaction = {
            'from': 'System',
            'to': mining_reward_address,
            'amount': self.mining_reward,
            'description': 'Mining reward',
            'timestamp': datetime.now().isoformat()
        }
        
        # Створюємо копію очікуючих транзакцій
        transactions_to_mine = self.pending_transactions.copy()
        transactions_to_mine.append(reward_transaction)
        
        # Створюємо новий блок
        new_block = Block(
            len(self.chain),
            transactions_to_mine,
            self.get_latest_block().hash
        )
        
        # Добуваємо блок
        new_block.mine_block(self.difficulty)
        
        # Додаємо блок до ланцюжка
        self.chain.append(new_block)
        
        # Очищуємо очікуючі транзакції
        self.pending_transactions = []
        
        return new_block
    
    def is_chain_valid(self) -> bool:
        """
        Перевіряє цілісність блокчейну
        
        Returns:
            True, якщо блокчейн валідний, False - якщо ні
        """
        for i in range(1, len(self.chain)):
            current_block = self.chain[i]
            previous_block = self.chain[i - 1]
            
            # Перевіряємо, чи хеш блоку відповідає його вмісту
            if current_block.hash != current_block.calculate_hash():
                print(f"Invalid hash for block {i}")
                return False
            
            # Перевіряємо, чи хеш попереднього блоку відповідає
            if current_block.previous_hash != previous_block.hash:
                print(f"Invalid previous hash for block {i}")
                return False
            
            # Перевіряємо Proof of Work
            if not current_block.hash.startswith("0" * self.difficulty):
                print(f"Block {i} doesn't meet difficulty requirement")
                return False
        
        return True
    
    def get_balance(self, address: str) -> float:
        """
        Обчислює баланс адреси
        
        Args:
            address: Адреса для перевірки балансу
            
        Returns:
            Баланс адреси
        """
        balance = 0.0
        
        for block in self.chain:
            for transaction in block.transactions:
                if transaction['from'] == address:
                    balance -= transaction['amount']
                if transaction['to'] == address:
                    balance += transaction['amount']
        
        return balance
    
    def get_chain_info(self) -> Dict[str, Any]:
        """
        Повертає інформацію про блокчейн
        
        Returns:
            Словник з інформацією про блокчейн
        """
        return {
            'chain_length': len(self.chain),
            'difficulty': self.difficulty,
            'pending_transactions': len(self.pending_transactions),
            'is_valid': self.is_chain_valid()
        }
    
    def print_chain(self) -> None:
        """
        Виводить інформацію про всі блоки у блокчейні
        """
        print("=" * 80)
        print("БЛОКЧЕЙН")
        print("=" * 80)
        
        for block in self.chain:
            print(block)
            print("-" * 40)
        
        print(f"Загальна кількість блоків: {len(self.chain)}")
        print(f"Валідність ланцюжка: {'Валідний' if self.is_chain_valid() else 'Невалідний'}")
        print("=" * 80)
