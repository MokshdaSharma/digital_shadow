import os
import ast
import json

def analyze_dir(path):
    stats = {
        "total_files": 0,
        "total_lines": 0,
        "empty_files": [],
        "missing_modules": [],
        "small_files": [],
        "packages": []
    }
    for root, dirs, files in os.walk(path):
        rel_root = os.path.relpath(root, path)
        if rel_root == ".": rel_root = ""
        
        # Check if it's a package
        if "__init__.py" in files:
            stats["packages"].append(rel_root)
        else:
            if rel_root != "":
                stats["missing_modules"].append(rel_root + " (missing __init__.py)")

        for f in files:
            if not f.endswith(".py"): continue
            stats["total_files"] += 1
            file_path = os.path.join(root, f)
            rel_path = os.path.join(rel_root, f)
            
            with open(file_path, "r", encoding="utf-8") as file:
                lines = file.readlines()
                line_count = len(lines)
                stats["total_lines"] += line_count
                
                if line_count == 0:
                    stats["empty_files"].append(rel_path)
                elif line_count < 15 and f != "__init__.py":
                    stats["small_files"].append(rel_path)
                    
    return stats

if __name__ == "__main__":
    print(json.dumps(analyze_dir("src/digital_shadow"), indent=2))
