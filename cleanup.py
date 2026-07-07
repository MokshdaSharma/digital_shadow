import os
import ast

def is_empty_or_useless(filepath):
    if os.path.basename(filepath) == '__init__.py':
        return False
    if os.path.getsize(filepath) == 0:
        return True
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            content = f.read()
        if not content.strip():
            return True
        
        # Parse AST to see if it only contains a docstring and pass
        tree = ast.parse(content)
        for node in tree.body:
            if isinstance(node, ast.Expr) and isinstance(node.value, (ast.Str, ast.Constant)):
                continue # It's a docstring
            if isinstance(node, ast.Pass):
                continue
            # If we find any other statement, it's not empty
            return False
        return True
    except Exception:
        return False

deleted = 0
for root, dirs, files in os.walk('src'):
    for file in files:
        if file.endswith('.py'):
            filepath = os.path.join(root, file)
            if is_empty_or_useless(filepath):
                print(f'Deleting {filepath}')
                os.remove(filepath)
                deleted += 1

print(f'Total deleted: {deleted}')
