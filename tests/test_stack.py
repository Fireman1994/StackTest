import unittest
from Classes.Stack import Node, Stack


class TestNode(unittest.TestCase):
    def test_01(self):
        node1 = Node(1)
        node2 = Node(2, node1)
        self.assertEqual(node1.data, 1)
        self.assertEqual(node1.next_node, None)
        self.assertEqual(node2.data, 2)
        self.assertEqual(node2.next_node, node1)


class TestStack(unittest.TestCase):
    def setUp(self):
        self.stack = Stack(stack_size=3)

    def test_02_push_and_size(self):
        self.stack.push(1)
        self.stack.push(2)
        self.assertEqual(self.stack.size_stack(), 2)
        self.assertEqual(self.stack.top.data, 2)

    def test_03_push_overflow(self):
        self.stack.push(1)
        self.stack.push(2)
        self.stack.push(3)
        self.stack.push(4)
        self.assertEqual(self.stack.size_stack(), 3)
        self.assertEqual(self.stack.top.data, 3)

    def test_04_pop(self):
        self.stack.push(1)
        self.stack.push(2)
        self.assertEqual(self.stack.pop(), 2)
        self.assertEqual(self.stack.size_stack(), 1)

    def test_05_pop_empty(self):
        self.assertIsNone(self.stack.pop())

    def test_06_is_empty(self):
        self.assertTrue(self.stack.is_empty())
        self.stack.push(1)
        self.assertFalse(self.stack.is_empty())

    def test_07_is_full(self):
        self.assertFalse(self.stack.is_full())
        self.stack.push(1)
        self.stack.push(2)
        self.stack.push(3)
        self.assertTrue(self.stack.is_full())

    def test_08_clear_stack(self):
        self.stack.push(1)
        self.stack.push(2)
        self.stack.clear_stack()
        self.assertTrue(self.stack.is_empty())
        self.assertEqual(self.stack.size_stack(), 0)

    def test_09_get_data(self):
        self.stack.push("Data1")
        self.stack.push("Data2")
        self.assertEqual(self.stack.get_data(0), "Data2")
        self.assertEqual(self.stack.get_data(1), "Data1")
        self.assertEqual(self.stack.get_data(5), "Out of range")

    def test_10_counter_int(self):
        big_stack = Stack(stack_size=5)
        big_stack.push(1)
        big_stack.push(1.5)
        big_stack.push(2)
        big_stack.push(2.5)
        big_stack.push(3)
        self.assertEqual(big_stack.counter_int(), 3)


if __name__ == "__main__":
    unittest.main()
