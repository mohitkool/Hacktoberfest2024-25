import ast
import os

def find_bare_except(base_dir='.'):
    for root, _, files in os.walk(base_dir):
        for f in files:
            if f.endswith('.py'):
                path = os.path.join(root, f)
                with open(path, encoding='utf-8') as file:
                    try:
                        tree = ast.parse(file.read(), filename=path)
                    except SyntaxError:
                        continue
                for node in ast.walk(tree):
                    if isinstance(node, ast.ExceptHandler) and node.type is None:
                        print(f"⚠️ Bare 'except:' found in {path}:{node.lineno}")

if __name__ == "__main__":
    find_bare_except()
