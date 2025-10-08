# Calculator Application – Module 5

---

#  1. Features

- **REPL Interface**: Interactive Read-Eval-Print Loop for continuous user interaction.  
- Advanced arithmetic operations (add, subtract, multiply, divide, power, root)
- Observer, Memento, Strategy, and Factory design patterns
- Persistent history via pandas CSV
- Configurable environment variables via `.env`
- Undo/Redo functionality
- Full REPL command interface


# 2. Setup 

   1. **Clone the repository**
   ```bash
   git clone <git@github.com:kaw393939/module4_is601.git>
   cd <module4_is601> 
   ``` 
   2. **Create a virtual environment**
   ```bash
   python3 -m venv venv
   source venv/bin/activate   
   ```

   3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

# 3. Running the Calculator(VSCODE)

   Run the REPL:
   ```bash
   python main.py 

   ```  
   Example usage: 
   ```sql 
   Enter an operation (add, subtract, multiply, divide, power, modulus, log ) and two numbers, or 'exit' to quit: add 2 3
   Result: 5.0
   ```
   Type "exit" to quit. 

# 4. Running Tests 

   Run all tests. 
   ```bash 
   pytest 
   ```
   Run with coverage
   ```bash
   pytest --cov=app --cov-report=term-missing
   ```
Coverage must be 100% for GitHub Actions to pass.
