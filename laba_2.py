class Node():
    _data = None
    _next = None

    def __init__(self, data):
        self._data = data

class LinkedList():
    def __init__(self):
        self._head = None

    def append_begin(self, data):
        node = Node(data)
        node._next = self._head
        self._head = node

    def append_end(self, data):
        node = Node(data)
        if self._head is None:
            self._head = node
        else:
            current = self._head
            while current._next is not None:
                current = current._next
            current._next = node

    def count_frequencies(self):
        freq_dict = {}
        current = self._head
        while current is not None:
            freq_dict[current._data] = freq_dict.get(current._data, 0) + 1
            current = current._next
        return freq_dict

    def split_list(self, head):
        if head is None or head._next is None:
            return head, None

        slow = head
        fast = head._next

        while fast and fast._next:
            slow = slow._next
            fast = fast._next._next

        mid = slow._next
        slow._next = None
        return head, mid

    def merge(self, left, right, freq_dict):
        if not left:
            return right
        if not right:
            return left

        # Sort by frequency in descending order, then by value in ascending order
        if (freq_dict[left._data], -left._data) > (freq_dict[right._data], -right._data):
            result = left
            result._next = self.merge(left._next, right, freq_dict)
        else:
            result = right
            result._next = self.merge(left, right._next, freq_dict)

        return result

    def merge_sort(self, head, freq_dict):
        if head is None or head._next is None:
            return head  # Base case: list with 0 or 1 element is already sorted

        left, right = self.split_list(head)  # Split list into two halves
        left = self.merge_sort(left, freq_dict)    # Recursively sort the left half
        right = self.merge_sort(right, freq_dict)  # Recursively sort the right half
        return self.merge(left, right, freq_dict)  # Merge the two sorted halves

    def sort(self):
        freq_dict = self.count_frequencies()  # Count frequencies
        self._head = self.merge_sort(self._head, freq_dict)  # Sort based on frequency

    def print_all(self):
        current = self._head
        while current is not None:
            print(current._data)
            current = current._next


# Example usage
ll = LinkedList()
ll.append_begin(35)
ll.append_begin(985)
ll.append_begin(76)
ll.append_begin(8)

ll.append_end(88)
ll.append_end(88)
ll.append_end(-4)
ll.append_end(110)
ll.append_end(76)

print("\nOriginal list:")
ll.print_all()

print("\nList after merge sorting by descending frequency:")
ll.sort()
ll.print_all()
