from memory import Memory
import ast

COMPUTE_ZONE = {"x": 300, "y": 80}

class Executor:
    def __init__(self):
        self.memory = Memory()
        self.steps = []

    def execute(self, nodes):
        for node in nodes:
            if node["type"] == "assign":
                self.handle_assign(node)

            elif node["type"] == "for":
                self.handle_for(node)

        return self.steps

    def handle_assign(self, node):
        var = node["target"]
        value = node["value"]

        # number
        if isinstance(value, ast.Constant):
            loc = self.memory.alloc_stack(var, value.value)
            self.steps.append({
                "action": "create",
                "var": var,
                "value": value.value,
                "to": loc
            })

        # list
        elif isinstance(value, ast.List):
            vals = [el.value for el in value.elts]
            loc = self.memory.alloc_heap(var, vals)
            self.steps.append({
                "action": "create",
                "var": var,
                "value": vals,
                "to": loc
            })

        # binary op
        elif isinstance(value, ast.BinOp):
            left = value.left.id
            right = value.right.id

            self.read(left)
            self.read(right)

            result = (
                self.memory.get(left)["value"]
                + self.memory.get(right)["value"]
            )

            self.steps.append({
                "action": "compute",
                "op": "+",
                "result": result,
                "at": COMPUTE_ZONE
            })

            loc = self.memory.alloc_stack(var, result)
            self.steps.append({
                "action": "update",
                "var": var,
                "value": result,
                "to": loc
            })

    def handle_for(self, node):
        iterable = self.memory.heap[node["iter"]]

        for item in iterable["value"]:
            loc = self.memory.alloc_stack(node["var"], item)
            self.steps.append({
                "action": "loop_iter",
                "var": node["var"],
                "value": item,
                "to": loc
            })

    def read(self, var):
        loc = self.memory.get(var)
        self.steps.append({
            "action": "read",
            "var": var,
            "from": loc,
            "to": COMPUTE_ZONE
        })
