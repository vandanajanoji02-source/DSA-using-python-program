from typing import Optional


class ListNode:
    def __init__(self, val: int = 0, next_node: Optional["ListNode"] = None) -> None:
        self.val = val
        self.next = next_node


class Solution:
    def addTwoNumbers(
        self, l1: Optional[ListNode], l2: Optional[ListNode]
    ) -> Optional[ListNode]:
        dummy = ListNode()
        current = dummy
        carry = 0

        while l1 is not None or l2 is not None or carry:
            total = carry

            if l1 is not None:
                total += l1.val
                l1 = l1.next

            if l2 is not None:
                total += l2.val
                l2 = l2.next

            carry, digit = divmod(total, 10)
            current.next = ListNode(digit)
            current = current.next

        return dummy.next


def build_list(digits: list[int]) -> Optional[ListNode]:
    dummy = ListNode()
    current = dummy

    for digit in digits:
        current.next = ListNode(digit)
        current = current.next

    return dummy.next


def list_to_string(node: Optional[ListNode]) -> str:
    values = []
    while node is not None:
        values.append(str(node.val))
        node = node.next
    return " -> ".join(values)


if __name__ == "__main__":
    number1 = build_list([2, 4, 3])
    number2 = build_list([5, 6, 4])

    result = Solution().addTwoNumbers(number1, number2)
    print("Result:", list_to_string(result))
