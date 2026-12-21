import unittest


def add(a, b):
    return a + b


def is_adult(age):
    return age >= 18


class TestFunctions(unittest.TestCase):
    # 测试1：加法正常情况
    def test_add_normal(self):
        self.assertEqual(add(3, 5), 8)

    # 测试2：加法负数情况
    def test_add_negative(self):
        self.assertEqual(add(-2, -3), -5)

    # 测试3：成年判断
    def test_is_adult(self):
        self.assertTrue(is_adult(20))
        self.assertFalse(is_adult(15))

    # 测试4：断言返回类型
    def test_add_type(self):
        self.assertIsInstance(add(1, 2), int)


if __name__ == "__main__":
    unittest.main()
