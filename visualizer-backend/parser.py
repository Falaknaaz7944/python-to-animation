import ast

class Parser(ast.NodeVisitor):
    def __init__(self):
        self.nodes = []

    def visit_Assign(self, node):
        target = node.targets[0].id
        self.nodes.append({
            "type": "assign",
            "target": target,
            "value": node.value
        })

    def visit_For(self, node):
        self.nodes.append({
            "type": "for",
            "var": node.target.id,
            "iter": node.iter.id,
            "body": node.body
        })

def parse_code(code):
    tree = ast.parse(code)
    parser = Parser()
    parser.visit(tree)
    return parser.nodes
