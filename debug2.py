# Save as debug2.py in backend/ and run to check node bytes
import sys
sys.path.insert(0, '.')
from analysis.tree_sitter_adapter import extract_tree_sitter_features
from analysis.language_config import get_node_types

ts_data  = extract_tree_sitter_features('server.py')
tree     = ts_data["tree"]
code     = ts_data["code"]

# Check if code is bytes or string
print(f"Code type: {type(code)}")
print(f"First 100 chars: {repr(code[:100])}")

# Find first function_definition
def find_first_func(node):
    if node.type == 'function_definition':
        name_node = node.child_by_field_name('name')
        print(f"\nFunction node:")
        print(f"  node.start_byte={node.start_byte}, node.end_byte={node.end_byte}")
        if name_node:
            print(f"  name_node.start_byte={name_node.start_byte}, name_node.end_byte={name_node.end_byte}")
            print(f"  name via bytes slice: {repr(code[name_node.start_byte:name_node.end_byte])}")
            print(f"  name via node.text:   {repr(name_node.text)}")
        return True
    for child in node.children:
        if find_first_func(child):
            return True

find_first_func(tree.root_node)