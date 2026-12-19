from typing import Optional


class ListNode:
    def __init__(self, val: int = 0, next_node: Optional["ListNode"] = None) -> None:
        self.val = val
        self.next = next_node


class Solution:
    def mergeTwoLists(
        self, list1: Optional[ListNode], list2: Optional[ListNode]
    ) -> Optional[ListNode]:
        dummy = ListNode()
        current = dummy

        while list1 is not None and list2 is not None:
            if list1.val <= list2.val:
                current.next = list1
                list1 = list1.next
            else:
                current.next = list2
                list2 = list2.next

            current = current.next

        current.next = list1 if list1 is not None else list2
        return dummy.next


def build_list(values: list[int]) -> Optional[ListNode]:
    dummy = ListNode()
    current = dummy

    for value in values:
        current.next = ListNode(value)
        current = current.next

    return dummy.next


def list_to_string(node: Optional[ListNode]) -> str:
    values = []
    while node is not None:
        values.append(str(node.val))
        node = node.next
    return " -> ".join(values)


if __name__ == "__main__":
    list1 = build_list([1, 2, 4])
    list2 = build_list([1, 3, 4])
    merged = Solution().mergeTwoLists(list1, list2)
    print("Merged:", list_to_string(merged))
