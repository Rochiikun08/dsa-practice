class MyQueue(object):

    def __init__(self):
        self.inbox = []
        self.outbox = []

    def push(self, x):
        """
        :type x: int
        :rtype: None
        """
        self.inbox.append(x)
        

    def pop(self):
        """
        :rtype: int
        """
        self._move()
        return self.outbox.pop()
        

    def peek(self):
        """
        :rtype: int
        """
        self._move()
        return self.outbox[-1]

    def empty(self):
        """
        :rtype: bool
        """
        return not self.inbox and not self.outbox
    
    def _move(self):
        if not self.outbox:
            while self.inbox:
                self.outbox.append(self.inbox.pop())


# Your MyQueue object will be instantiated and called as such:
# obj = MyQueue()
# obj.push(x)
# param_2 = obj.pop()
# param_3 = obj.peek()
# param_4 = obj.empty()