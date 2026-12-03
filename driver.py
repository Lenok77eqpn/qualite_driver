#Улучшение от шизы
import json
import sys

def load_tests(filepath):
    with open(filepath, 'r', encoding='utf-8') as f:
        return json.load(f)

def run_tests(module_name, tests):
    try:
        module = __import__(module_name)
    except ImportError:
        print("Ошибка: модуль " + module_name + " не найден.")
        return

    passed = 0
    failed = 0
    print("--- Запуск тестов ---")
    
    for test in tests:
        func_name = test['function']
        args = test['args']
        expected = test['expected']
        
        if hasattr(module, func_name):
            func = getattr(module, func_name)
            result = func(*args)
            
            if result == expected:
                print("[OK] " + func_name + str(tuple(args)) + " = " + str(result))
                passed += 1
            else:
                print("[FAIL] " + func_name + str(tuple(args)) + ": ожидалось " + str(expected) + ", получено " + str(result))
                failed += 1
        else:
            print("[ERROR] Функция " + func_name + " не найдена в модуле.")
            failed += 1
            
    print("\nИтого: Пройдено: " + str(passed) + ", Провалено: " + str(failed))

if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Использование: python driver.py <модуль> <файл_с_тестами>")
    else:
        module_name = sys.argv[1]
        test_file = sys.argv[2]
        tests = load_tests(test_file)
        run_tests(module_name, tests)
