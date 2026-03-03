import json
import os
import sys

try:
    from ruamel.yaml import YAML
except ImportError:
    print("Error: ruamel.yaml is not installed. Please install it using 'pip install ruamel.yaml'")
    sys.exit(1)

def transform_node(name, data):
    """
    Recursively transforms the YAML structure to the standard JSON object structure.
    
    data can be:
    - None (leaf node)
    - A string (leaf node name, but name is already passed)
    - A list (children)
    - A dictionary (properties and/or children)
    """
    result = {"name": name}
    
    if data is None:
        return result
    
    if isinstance(data, str):
        # This case shouldn't happen with the new logic but for safety
        return {"name": data}
        
    if isinstance(data, list):
        children = []
        for child in data:
            if isinstance(child, str):
                children.append({"name": child})
            elif isinstance(child, dict):
                for k, v in child.items():
                    children.append(transform_node(k, v))
        if children:
            result["children"] = children
        return result

    if isinstance(data, dict):
        # Extract properties
        for prop in ['output', 'reqs']:
            if prop in data:
                result[prop] = data[prop]
        
        # Extract children
        children_raw = data.get('children', [])
        if not children_raw:
            # Check if there are other keys that might be children (excluding properties)
            potential_children = {k: v for k, v in data.items() if k not in ['output', 'reqs', 'children']}
            if potential_children:
                children = []
                for k, v in potential_children.items():
                    children.append(transform_node(k, v))
                if children:
                    result["children"] = children
        else:
            children = []
            for child in children_raw:
                if isinstance(child, str):
                    children.append({"name": child})
                elif isinstance(child, dict):
                    for k, v in child.items():
                        children.append(transform_node(k, v))
            if children:
                result["children"] = children
                
    return result

def sync_data():
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    yaml_path = os.path.join(base_dir, 'data.yaml')
    json_path = os.path.join(base_dir, 'vue-app', 'public', 'data.json')

    if not os.path.exists(yaml_path):
        print(f"Error: {yaml_path} not found.")
        sys.exit(1)

    print(f"Reading {yaml_path}...")
    yaml = YAML(typ='safe')
    with open(yaml_path, 'r', encoding='utf-8') as f:
        data = yaml.load(f)

    if not isinstance(data, dict) or len(data) != 1:
        print("Error: YAML root must be a single dictionary key.")
        sys.exit(1)

    root_name = list(data.keys())[0]
    root_content = data[root_name]

    print("Transforming data structure...")
    json_data = transform_node(root_name, root_content)

    print(f"Writing to {json_path}...")
    with open(json_path, 'w', encoding='utf-8') as f:
        json.dump(json_data, f, ensure_ascii=False, indent=2)

    print("Sync complete.")

if __name__ == "__main__":
    sync_data()
