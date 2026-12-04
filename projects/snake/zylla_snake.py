import math
import random
import dudraw
import time
class Vector:
    def __init__(self, some_x=0, some_y=0):
        self.x = some_x
        self.y = some_y

    def limit(self, l):
        if(self.length() >= l):
            self.resize(l)

    def resize(self, l):
        length = math.sqrt(self.x ** 2 + self.y**2)
        self.x *= (l/length)
        self.y *= (l/length)

    def __add__(self, other_vector):
        return Vector(self.x+other_vector.x, self.y + other_vector.y)

    def __sub__(self, other_vector):
        return Vector(self.x-other_vector.x, self.y - other_vector.y)

    def __isub__(self, other_vector):
        self.x -= other_vector.x
        self.y -= other_vector.y
        return self

    def __iadd__(self, other_vector):
        self.x += other_vector.x
        self.y += other_vector.y
        return self

    def divide(self, s):
        self.x /= s
        self.y /= s

    def length(self):
        return math.sqrt(self.x**2 + self.y**2)

    def angle_in_radians(self):
        return math.tan((self.y/self.x))



class Node:
    """A single node in a doubly linked list."""

    def __init__(self, value = Vector(), prev_node=None, next_node=None):
        self.value = value
        self.prev = prev_node
        self.next = next_node

    def __str__(self):
        return str(self.value)

    def __repr__(self):
        return self.__str__()


class DoublyLinkedList:
    """A doubly linked list that stores values in Node objects."""

    def __init__(self):
        self.head = Node(None,None,None)
        self.tail = Node(None, self.head,None)
        self.head.next = self.tail
        self.size = 0

    def get_size(self):
        return self.size

    def is_empty(self):
        if self.size == 0:
            return True
        else:
            return False

    def __str__(self):
        string_rep = '['
        curr = self.head.next
        while curr is not self.tail:
            string_rep = string_rep + str(curr.value) + ','
            if curr.next is not self.tail:
                string_rep = string_rep + str(curr.value)
            curr = curr.next
        string_rep = string_rep+ ']'
        finished = string_rep
        return finished

    def add_first(self, value):
        temp = Node(value,self.head, self.head.next)
        temp.prev.next = temp
        temp.next.prev = temp
        self.size += 1

    def add_last(self, value):
        new_node = Node(value, self.tail.prev, self.tail)
        self.tail.prev.next = new_node
        self.tail.prev = new_node
        self.size += 1

    def remove_first(self):
        if self.is_empty():
            raise IndexError
        return self.remove_between(self.head,self.head.next.next)

    def remove_last(self):
        if self.is_empty():
            raise IndexError
        return self.remove_between(self.tail.prev.prev,self.tail)

    def remove_between(self, node1, node2):
        if node1 is None or node2 is None:
            raise(ValueError)
        if node1.next.next is not node2:
            raise(ValueError)
        temp =node1.next
        node1.next = node2
        node2.prev = node1
        self.size -= 1
        return temp.value

    def get(self, index: int):
        if index<0 or index> self.size-1:
            raise IndexError
        curr=self.head.next
        for _ in range(index):
            curr=curr.next
        return curr.value

    def remove_at_index(self, index: int):
        curr = self.head.next
        ret_val = 0
        temp = curr.prev
        if index<0 or index > self.size - 1:
            raise IndexError
        if index == 0:
            ret_val = self.head.next.value
            curr = curr.next
            self.head.next = curr
            curr.prev = self.head
            self.size -= 1
            return ret_val
        for _ in range(index):
            curr = curr.next
            ret_val = curr.value
            temp = curr.next.next
        curr.next = temp
        temp.prev = curr
        return ret_val

    def search(self, value):
        curr = self.head.next
        counter = 0
        while curr != self.tail:
            if curr.value == value:
               return counter
            curr = curr.next
            counter += 1
        return -1

    def first(self):
        if self.is_empty():
            raise IndexError
        return self.head.next.value

    def last(self):
        if self.is_empty():
            raise IndexError
        return self.tail.prev.value


class Food():
    def __init__(self, position = Vector()):
        self.x = position.x
        self.y = position.y
        self.amount = 0
        self.direction = ''
        self.color = dudraw.YELLOW

    def draw(self):
        dudraw.set_pen_color(self.color)
        dudraw.filled_square(self.x,self.y,.5)


class Snake:
    def __init__(self,position = Vector()):
        self.x= position.x
        self.y = position.y
        self.grow = 0
        self.body = DoublyLinkedList()
        self.body.add_first(position)

    def eat_food(self, other):
        if self.x == other.x and self.y ==other.y:
            self.grow += 1
            return True
        else:
            return False

    def move(self, direction: str = 'w'):
        self.direction = direction
        if self.collision():
            return
        if self.x >19 or self.y >19 or self.x <1 or self.y < 1:
            dudraw.set_pen_color(dudraw.BLACK)
            dudraw.set_font_size(18)
            dudraw.text(10,10,"Game Over")
            return
        if direction == 'w':
            self.y += 1
            self.body.add_first(Vector(self.x,self.y))
        if direction == 'd':
            self.x += 1
            self.body.add_first(Vector(self.x,self.y))
        if direction == 's':
            self.y -= 1
            self.body.add_first(Vector(self.x,self.y))
        if direction == 'a':
            self.x -= 1
            self.body.add_first(Vector(self.x,self.y))
        if self.grow == 1:
            self.grow -=1
        else:
            self.body.remove_last()

    def draw(self):
        current = self.body.head
        while current is not None:
            pos = current.value
            if pos is not None:
                if current == self.body.head.next:
                    dudraw.set_pen_color(dudraw.GREEN)
                    dudraw.filled_square(pos.x,pos.y,.5)
                    dudraw.set_pen_color(dudraw.WHITE)
                    dudraw.filled_circle(pos.x,pos.y,.3)
                    dudraw.set_pen_color(dudraw.BLACK)
                    dudraw.filled_ellipse(pos.x,pos.y,.1,.2)
                    dudraw.set_pen_color(dudraw.RED)
                    if self.direction == 'w':
                        dudraw.filled_rectangle(pos.x,pos.y+.5,.1,.2)
                    if self.direction == 'd':
                        dudraw.filled_rectangle(pos.x+.5,pos.y,.1,.2)
                    if self.direction == 's':
                        dudraw.filled_rectangle(pos.x,pos.y-.5,.1,.2)
                    if self.direction == 'a':
                        dudraw.filled_rectangle(pos.x-.5,pos.y,.1,.2)
                else:
                    dudraw.set_pen_color_rgb(random.randint(0,255),random.randint(0,255),random.randint(0,255))
                    dudraw.filled_square(pos.x,pos.y,.5)
            current = current.next

    def collision(self):
        head = self.body.head.next
        check = head.next
        while check is not self.body.tail:
            if check.value.x == head.value.x and check.value.y == head.value.y:
                dudraw.set_pen_color(dudraw.BLACK)
                dudraw.set_font_size(18)
                dudraw.text(10,10,"Game Over")
                return True
            check = check.next
        return False


def main():
    dudraw.set_x_scale(0,20)
    dudraw.set_y_scale(0,20)
    snakey = Snake(Vector(5,5))
    snakey.body.add_last(Vector(5,4))
    snakey.body.add_last(Vector(5,3))
    foody = Food(Vector(5,8))
    foody.amount+=1
    dudraw.set_canvas_size(400,400)
    limit = 20
    timer = 0
    key = 'w'
    while True:
        timer += 2
        dummy_key = dudraw.next_key_typed()
        if dummy_key == 'w' or dummy_key =='a' or dummy_key  =='s' or dummy_key == 'd':
            key = dummy_key
        if timer == limit:
            dudraw.clear()
            timer = 0
            snakey.move(key)
            snakey.draw()
            foody.draw()
            if snakey.eat_food(foody) == True:
                foody.amount  = foody.amount - 1
            if foody.amount == 0:
                foody = Food(Vector(random.randint(1,19), random.randint(1,19)))
                foody.amount +=1
        dudraw.show(40)

main()
