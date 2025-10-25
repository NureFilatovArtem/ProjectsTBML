#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Міні-блокчейн: Демонстрація роботи простого блокчейну
Автор: Студент
Дата: 2024
"""

from blockchain import Blockchain, Block
import time


def demonstrate_basic_blockchain():
    """
    Демонструє базову роботу блокчейну
    """
    print("ДЕМОНСТРАЦІЯ МІНІ-БЛОКЧЕЙНУ")
    print("=" * 50)
    
    # Створюємо новий блокчейн
    print("1. Створення нового блокчейну...")
    blockchain = Blockchain(difficulty=2)  # Зменшуємо складність для швидшої демонстрації
    
    # Виводимо генезис-блок
    print("\n2. Генезис-блок (перший блок):")
    print(blockchain.get_latest_block())
    
    # Додаємо транзакції
    print("\n3. Додавання транзакцій...")
    blockchain.add_transaction("Alice", "Bob", 50.0, "Переказ грошей")
    blockchain.add_transaction("Bob", "Charlie", 25.0, "Оплата послуг")
    blockchain.add_transaction("Charlie", "Alice", 10.0, "Повернення боргу")
    
    print(f"Додано {len(blockchain.pending_transactions)} транзакцій")
    
    # Добуваємо блок
    print("\n4. Добування блоку (Proof of Work)...")
    start_time = time.time()
    new_block = blockchain.mine_pending_transactions("Miner1")
    end_time = time.time()
    
    print(f"Блок добуто за {end_time - start_time:.2f} секунд")
    print(f"Nonce: {new_block.nonce}")
    print(f"Хеш: {new_block.hash}")
    
    # Додаємо ще кілька блоків
    print("\n5. Додавання більше транзакцій...")
    blockchain.add_transaction("Alice", "David", 30.0, "Покупка товарів")
    blockchain.add_transaction("David", "Bob", 15.0, "Оплата за роботу")
    
    start_time = time.time()
    blockchain.mine_pending_transactions("Miner2")
    end_time = time.time()
    
    print(f"Другий блок добуто за {end_time - start_time:.2f} секунд")
    
    # Виводимо весь блокчейн
    print("\n6. Весь блокчейн:")
    blockchain.print_chain()
    
    # Перевіряємо валідність
    print("\n7. Перевірка валідності блокчейну:")
    is_valid = blockchain.is_chain_valid()
    print(f"Блокчейн валідний: {'ТАК' if is_valid else 'НІ'}")
    
    # Показуємо баланси
    print("\n8. Баланси користувачів:")
    addresses = ["Alice", "Bob", "Charlie", "David", "Miner1", "Miner2"]
    for address in addresses:
        balance = blockchain.get_balance(address)
        print(f"{address}: {balance:.2f} монет")
    
    return blockchain


def demonstrate_tampering():
    """
    Демонструє, що зміна даних порушує цілісність блокчейну
    """
    print("\n\nДЕМОНСТРАЦІЯ ЗАХИСТУ ВІД ЗМІН")
    print("=" * 50)
    
    # Створюємо блокчейн
    blockchain = Blockchain(difficulty=1)
    
    # Додаємо транзакції та добуваємо блок
    blockchain.add_transaction("Alice", "Bob", 100.0, "Великий переказ")
    blockchain.mine_pending_transactions("Miner")
    
    print("Блокчейн до зміни:")
    print(f"Валідність: {'Валідний' if blockchain.is_chain_valid() else 'Невалідний'}")
    
    # Намагаємося змінити транзакцію
    print("\nСпроба змінити транзакцію...")
    blockchain.chain[1].transactions[0]['amount'] = 1000.0  # Змінюємо суму
    
    print("Блокчейн після зміни:")
    print(f"Валідність: {'Валідний' if blockchain.is_chain_valid() else 'Невалідний'}")
    print("Зміна виявлена! Блокчейн захищений від маніпуляцій.")


def demonstrate_proof_of_work():
    """
    Демонструє роботу механізму Proof of Work
    """
    print("\n\nДЕМОНСТРАЦІЯ PROOF OF WORK")
    print("=" * 50)
    
    difficulties = [1, 2, 3, 4]
    
    for difficulty in difficulties:
        print(f"\nТестування складності: {difficulty} нулів")
        
        blockchain = Blockchain(difficulty=difficulty)
        blockchain.add_transaction("Test", "User", 1.0, "Тестова транзакція")
        
        start_time = time.time()
        blockchain.mine_pending_transactions("TestMiner")
        end_time = time.time()
        
        block = blockchain.get_latest_block()
        print(f"Час добування: {end_time - start_time:.2f} секунд")
        print(f"Nonce: {block.nonce}")
        print(f"Хеш: {block.hash}")
        print(f"Починається з нулів: {block.hash.startswith('0' * difficulty)}")


def demonstrate_chain_validation():
    """
    Демонструє різні сценарії валідації блокчейну
    """
    print("\n\nДЕМОНСТРАЦІЯ ВАЛІДАЦІЇ ЛАНЦЮЖКА")
    print("=" * 50)
    
    # Створюємо валідний блокчейн
    blockchain = Blockchain(difficulty=1)
    blockchain.add_transaction("A", "B", 10.0, "Транзакція 1")
    blockchain.mine_pending_transactions("Miner1")
    blockchain.add_transaction("B", "C", 5.0, "Транзакція 2")
    blockchain.mine_pending_transactions("Miner2")
    
    print("1. Валідний блокчейн:")
    print(f"Валідність: {'Валідний' if blockchain.is_chain_valid() else 'Невалідний'}")
    
    # Порушуємо ланцюжок
    print("\n2. Порушення ланцюжка (зміна хешу попереднього блоку):")
    blockchain.chain[2].previous_hash = "fake_hash"
    print(f"Валідність: {'Валідний' if blockchain.is_chain_valid() else 'Невалідний'}")
    
    # Відновлюємо валідність
    blockchain.chain[2].previous_hash = blockchain.chain[1].hash
    print("\n3. Відновлення валідності:")
    print(f"Валідність: {'Валідний' if blockchain.is_chain_valid() else 'Невалідний'}")


def main():
    """
    Головна функція для запуску всіх демонстрацій
    """
    print("МІНІ-БЛОКЧЕЙН: ДЕМОНСТРАЦІЯ РОБОТИ")
    print("=" * 60)
    print("Цей проект демонструє основні принципи роботи блокчейну:")
    print("• Створення блоків з транзакціями")
    print("• Зв'язування блоків у ланцюжок")
    print("• Механізм консенсусу Proof of Work")
    print("• Валідація цілісності блокчейну")
    print("• Захист від маніпуляцій")
    print("=" * 60)
    
    try:
        # Основна демонстрація
        blockchain = demonstrate_basic_blockchain()
        
        # Демонстрація захисту від змін
        demonstrate_tampering()
        
        # Демонстрація Proof of Work
        demonstrate_proof_of_work()
        
        # Демонстрація валідації
        demonstrate_chain_validation()
        
        print("\n\nДЕМОНСТРАЦІЯ ЗАВЕРШЕНА!")
        print("=" * 60)
        print("Всі основні функції блокчейну продемонстровані успішно.")
        print("Блокчейн готовий до використання!")
        
    except Exception as e:
        print(f"\nПомилка під час виконання: {e}")
        print("Перевірте код та спробуйте знову.")


if __name__ == "__main__":
    main()
