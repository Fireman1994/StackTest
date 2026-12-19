class Node:
    def __init__(self, data, next_node=None):
        self.data = data
        self.next_node = next_node
"""Создали класс он же узел 
и инициализировали узел стека 
с данными и ссылкой на следующий узел"""

class Stack:
    def __init__(self, stack_size=5, top=None):
        self.stack_size = stack_size
        self.top = top  # через топ обращаемся к атрибутам ноды
    """Создали класс стека, ограничив в размере, 
    и задав вершину """

    def push(self, data):
        if self.size_stack() < self.stack_size:
            new_node = Node(data)
            new_node.next_node = self.top  # та вершина которая была
            self.top = new_node  # переназначаем вершину
        else:
            print("Stack overflow")
    """Функция добавления нового элемента с данными 
    на вершину стека, если он не заполнен."""

    def pop(self):
        if self.top:
            remove_last = self.top
            self.top = self.top.next_node
            return remove_last.data
        print("Stack is Empty")
        return None
    """Функция удаления и возврата данных с вершины,
    если стек пуст выводит что он пуст."""

    def is_empty(self):
        if self.top:
            return False
        else:
            return True
    """Функция проверки стека на пустоту"""

    def is_full(self):
        if self.stack_size == self.size_stack():
            return True
        else:
            return False
    """Функция проверки стека на максимальную наполненность"""

    def clear_stack(self):
        while self.top:
            self.pop()
    """Функция очищения стека"""

    def get_data(self, index):
        counter = 0
        stack_item = self.top
        while stack_item:
            if counter == index:
                return stack_item.data
            stack_item = stack_item.next_node
            counter += 1
        return f"Out of range"
    """Возвращает данные элемента по индексу,
    если индекс за пределами стека выводит соответствующее сообщение"""

    def size_stack(self):
        counter = 0
        stack_item = self.top
        while stack_item:
            counter += 1
            stack_item = stack_item.next_node
        return counter
    """Считает  и выводит количество элементов в стеке"""

    def counter_int(self):
        counter = 0
        stack_item = self.top
        while stack_item:
            if isinstance(stack_item.data, int):
                counter += 1
            stack_item = stack_item.next_node
        return counter
    """Считает элементы типа int(целое число) и выводит их количество"""


if __name__ == '__main__':
    stack = Stack()
    stack.push(1)
    stack.push("sta")
    stack.push(2)
    stack.push(2.5)
    stack.push("sta")
    print(stack.counter_int())
