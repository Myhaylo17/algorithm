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
        if self._head is None:     ##перевірка на наявність елементів у списку, якщо список
            self._head = node      ## порожній то робимо вузол який додається головним вузлом
        else:
            current = self._head
            while current._next is not None:
                current = current._next
            current._next = node

    def delete_duplicates(self):

        counts = {}
        current = self._head
        while current is not None:
            counts[current._data] = counts.get(current._data, 0) + 1
            current = current._next

        # Видалення елементів з дублікатами
        current = self._head
        prev = None
        while current is not None:
            if counts[current._data] > 1:
                if prev is None:
                    self._head = current._next   ## перший елемент
                else:
                    prev._next = current._next  ### не перший
            else:
                prev = current
            current = current._next

    def len_list(self):
        length = 0
        current = self._head
        while current is not None:
            length += 1
            current = current._next
        print(f"The length of the list is: {length}")
        return length

    def print_all(self):
        current = self._head
        while current is not None:
            print(current._data)
            current = current._next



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

print("The list before delete dublicates:")
ll.print_all()
ll.len_list()

ll.delete_duplicates()

print("The list after delete dublicates:")
ll.print_all()

ll.len_list()



