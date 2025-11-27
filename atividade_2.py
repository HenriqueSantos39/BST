from graphviz import Digraph
import random

class Node:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None

class BinarySearchTree:
    def __init__(self):
        self.root = None

    def insert(self, value):
        if not self.root:
            self.root = Node(value)
        else:
            self._insert(self.root, value)

    def _insert(self, current, value):
        if value < current.value:
            if current.left is None:
                current.left = Node(value)
            else:
                self._insert(current.left, value)
        else:
            if current.right is None:
                current.right = Node(value)
            else:
                self._insert(current.right, value)

    def search(self, value):
        return self._search(self.root, value)

    def _search(self, current, value):
        if current is None:
            return None
        if current.value == value:
            return current
        elif value < current.value:
            return self._search(current.left, value)
        else:
            return self._search(current.right, value)

    def delete(self, value):
        self.root = self._delete(self.root, value)

    def _delete(self, current, value):
        if current is None:
            return current

        if value < current.value:
            current.left = self._delete(current.left, value)
        elif value > current.value:
            current.right = self._delete(current.right, value)
        else:
            if current.left is None:
                return current.right
            elif current.right is None:
                return current.left

            temp = self._minValueNode(current.right)
            current.value = temp.value
            current.right = self._delete(current.right, temp.value)

        return current

    def _minValueNode(self, node):
        current = node
        while current.left is not None:
            current = current.left
        return current

    def height(self):
        return self._height(self.root)

    def _height(self, node):
        if node is None:
            return -1
        return 1 + max(self._height(node.left), self._height(node.right))

    def depth(self, value):
        return self._depth(self.root, value, 0)

    def _depth(self, current, value, level):
        if current is None:
            return -1
        if current.value == value:
            return level
        elif value < current.value:
            return self._depth(current.left, value, level + 1)
        else:
            return self._depth(current.right, value, level + 1)

    def visualize(self, filename="tree"):
        dot = Digraph()
        if self.root:
            self._add_nodes(dot, self.root)
        dot.render(filename, format='png', cleanup=True)

    def _add_nodes(self, dot, node):
        dot.node(str(node.value))
        if node.left:
            dot.edge(str(node.value), str(node.left.value))
            self._add_nodes(dot, node.left)
        if node.right:
            dot.edge(str(node.value), str(node.right.value))
            self._add_nodes(dot, node.right)

if __name__ == "__main__":

    print("===== ÁRVORE COM VALORES FIXOS =====")
    valores_fixos = [55, 30, 80, 20, 45, 70, 90]
    bst = BinarySearchTree()
    for v in valores_fixos:
        bst.insert(v)

    bst.visualize("arvore_fixa_before")

    print("Busca pelo valor 45:", bst.search(45) is not None)

    print("Removendo valor 30...")
    bst.delete(30)

    bst.visualize("arvore_fixa_after_delete")

    print("Inserindo valor 50...")
    bst.insert(50)

    bst.visualize("arvore_fixa_after_insert")

    print("Altura da árvore:", bst.height())
    print("Profundidade do valor 45:", bst.depth(45))

    print("===== ÁRVORE COM VALORES ALEATÓRIOS =====")
    bst_random = BinarySearchTree()
    random_values = random.sample(range(1, 200), 15)

    print("Valores gerados:", random_values)

    for v in random_values:
        bst_random.insert(v)

    bst_random.visualize("arvore_random")

    print("Altura da árvore aleatória:", bst_random.height())
