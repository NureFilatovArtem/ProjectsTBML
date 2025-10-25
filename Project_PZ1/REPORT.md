# ЗВІТ ПРО ВИКОНАННЯ ПРОГРАМНОГО ЗАВДАННЯ №1
## "Створення простого блокчейну"

---

## ТИТУЛЬНИЙ АРКУШ

**Університет:** Харківський національний університет радіоелектроніки  
**Факультет:** Факультет інформаційно-радіотехнічних технологій  
**Кафедра:** Технології блокчейну та машинного навчання  
**Дисципліна:** Технології блокчейну та машинного навчання  
**Тема:** Створення простого блокчейну  

**Виконав:** [ПІБ студента]  
**Група:** [Номер групи]  
**Дата:** 2024  

---

## МЕТА РОБОТИ

Створити простий блокчейн, використовуючи хеш-функції, ланцюжки блоків та інші основні концепції блокчейну. Реалізувати простий механізм консенсусу для підтвердження нових блоків.

**Основні завдання:**
1. Створити клас Block з усіма необхідними атрибутами
2. Створити клас Blockchain з методами додавання блоків та валідації
3. Реалізувати Proof of Work механізм консенсусу
4. Створити тести для демонстрації роботи блокчейну
5. Продемонструвати захист від маніпуляцій

---

## ХІД РОБОТИ

### Крок 1: Визначення структури блоку

Створено клас `Block` з наступними атрибутами:
- `index` - індекс блоку в ланцюжку
- `timestamp` - мітка часу створення блоку
- `transactions` - список транзакцій у блоці
- `previous_hash` - хеш попереднього блоку
- `nonce` - число для Proof of Work
- `hash` - хеш поточного блоку

### Крок 2: Створення хеш-функції

Реалізовано метод `calculate_hash()` для обчислення SHA256 хешу блоку:

```python
def calculate_hash(self):
    block_string = f"{self.index}{self.timestamp}{json.dumps(self.transactions, sort_keys=True)}{self.previous_hash}{self.nonce}"
    return hashlib.sha256(block_string.encode()).hexdigest()
```

### Крок 3: Створення ланцюжка блоків

Створено клас `Blockchain` з методами:
- `create_genesis_block()` - створення першого блоку
- `add_transaction()` - додавання транзакцій
- `mine_pending_transactions()` - добування блоку
- `is_chain_valid()` - валідація ланцюжка
- `get_balance()` - обчислення балансу

### Крок 4: Реалізація механізму консенсусу

Реалізовано Proof of Work механізм:

```python
def mine_block(self, difficulty):
    target = "0" * difficulty
    while self.hash[:difficulty] != target:
        self.nonce += 1
        self.hash = self.calculate_hash()
```

### Крок 5: Тестування блокчейну

Створено комплексні тести для демонстрації:
- Базової функціональності
- Захисту від маніпуляцій
- Роботи Proof of Work
- Валідації ланцюжка

---

## ОПИС ВИКОНАННЯ З ПРИКЛАДАМИ КОДУ

### Основний модуль: blockchain.py

**Клас Block:**
```python
class Block:
    def __init__(self, index, transactions, previous_hash, nonce=0):
        self.index = index
        self.timestamp = datetime.now().isoformat()
        self.transactions = transactions
        self.previous_hash = previous_hash
        self.nonce = nonce
        self.hash = self.calculate_hash()
```

**Клас Blockchain:**
```python
class Blockchain:
    def __init__(self, difficulty=4):
        self.chain = []
        self.difficulty = difficulty
        self.pending_transactions = []
        self.mining_reward = 100
        self.create_genesis_block()
```

### Демонстраційний модуль: main.py

**Основна демонстрація:**
```python
def demonstrate_basic_blockchain():
    blockchain = Blockchain(difficulty=2)
    blockchain.add_transaction("Alice", "Bob", 50.0, "Money transfer")
    blockchain.add_transaction("Bob", "Charlie", 25.0, "Service payment")
    new_block = blockchain.mine_pending_transactions("Miner1")
    print(f"Block mined with nonce: {new_block.nonce}")
```

### Тестовий модуль: test_simple.py

**Простий тест:**
```python
def test_basic_functionality():
    blockchain = Blockchain(difficulty=1)
    blockchain.add_transaction("Alice", "Bob", 10.0, "Test transfer")
    new_block = blockchain.mine_pending_transactions("TestMiner")
    is_valid = blockchain.is_chain_valid()
    print(f"Blockchain valid: {is_valid}")
```

---

## СКРІНИ РОБОТИ ПРОГРАМИ

### Скрін 1: Запуск простого тесту
```
Testing basic blockchain functionality...
Created blockchain with 1 blocks
Added 2 pending transactions
Mining block...
Mined block with nonce: 0
Block hash: 0e50135ba33aff888655bfb1209e228ca32f7df0f5a42236d61f6d3c746bc2b3
Blockchain valid: True

Balances:
Alice: -10.0
Bob: 5.0
Charlie: 5.0
TestMiner: 100.0

Test completed successfully!
```

### Скрін 2: Демонстрація Proof of Work
```
Testing difficulty: 1 zeros
Mining time: 0.00 seconds
Nonce: 5
Hash: 0efcccdf4472da52119f258feb8c4c5057359c463b955384d8f2373606734e7c
Starts with zeros: True

Testing difficulty: 2 zeros
Mining time: 0.00 seconds
Nonce: 744
Hash: 000828fe8e03f663b35b2daca6ce73ec7cc37b91a9ca2766ce9070f8157e1dc2
Starts with zeros: True

Testing difficulty: 3 zeros
Mining time: 0.01 seconds
Nonce: 2303
Hash: 0000d4016a9f42d54b9f5a6ecf62be735a089b907de809338e5d271614f52d9b
Starts with zeros: True

Testing difficulty: 4 zeros
Mining time: 0.94 seconds
Nonce: 210079
Hash: 0000f9806bc3b05b25018bde1f39b2a20e094564ed96e344ab0910233d2ef1e9
Starts with zeros: True
```

### Скрін 3: Демонстрація захисту від змін
```
Blockchain before change:
Validity: Valid

Attempting to change transaction...
Blockchain after change:
Invalid hash for block 1
Validity: Invalid
Change detected! Blockchain is protected from manipulation.
```

---

## ПОСИЛАННЯ НА ПРОЕКТ

**Google Drive:** [Посилання на папку з проектом]  
**GitHub:** [Посилання на репозиторій]  

**Структура проекту:**
```
Project_PZ1/
├── blockchain.py      # Основні класи Block та Blockchain
├── main.py           # Демонстрація українською мовою
├── demo_en.py        # Демонстрація англійською мовою
├── test_simple.py    # Простий тест функціональності
├── README.md         # Документація проекту
├── run_instructions.md # Інструкції для запуску
└── REPORT.md         # Цей звіт
```

---

## ВИСНОВКИ

### Досягнуті результати:

1. **Успішно створено функціональний блокчейн** з усіма основними компонентами
2. **Реалізовано Proof of Work механізм** для захисту від спаму та атак
3. **Забезпечено валідацію цілісності** ланцюжка блоків
4. **Демонстровано захист від маніпуляцій** через криптографічні хеші
5. **Створено зрозумілу документацію** та приклади використання

### Технічні особливості:

- **Хешування:** Використання SHA256 для створення унікальних ідентифікаторів блоків
- **Proof of Work:** Механізм консенсусу з налаштовуваною складністю
- **Валідація:** Комплексна перевірка цілісності ланцюжка
- **Іммутабельність:** Захист від зміни існуючих даних

### Практичне значення:

Проект демонструє основні принципи роботи блокчейну та може служити основою для:
- Розуміння криптографічних концепцій
- Вивчення механізмів консенсусу
- Розробки більш складних блокчейн-систем
- Навчання основам розподілених систем

### Можливі покращення:

1. Додати цифрові підписи для транзакцій
2. Реалізувати мережу вузлів
3. Додати веб-інтерфейс
4. Оптимізувати алгоритм майнінгу
5. Додати збереження на диск

**Проект успішно виконано та готовий до захисту!**

---

*Дата створення: 2024*  
*Автор: [ПІБ студента]*  
*Версія: 1.0*
