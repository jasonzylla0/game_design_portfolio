'''
Docstring for Zyll_PROJECT4
author: Jason Zylla
'''

import dudraw


class Dancer:
    #initializes Dancer class object with default values
    def __init__(self, x: float =1, y: float=1, target_x:float=1,target_y:float=1):
        self.x_position = x
        self.y_postion = y
        self.target_x = target_x
        self.target_y = target_y

    def __str__(self):
        return f'Dancer  {self.x_position},{self.y_postion}  target: {self.target_x}, {self.target_y}'

    def draw(self):
        dudraw.set_pen_color(dudraw.BLACK)
        dudraw.filled_circle(self.x_position,self.y_postion, .01)
        pass

    def move(self):
        self.x_position =  self.x_position+ ((self.target_x - self.x_position) *.15)
        self.y_postion =  self.y_postion +((self.target_y - self.y_postion)*.15)

    def set_target_first(self):
        self.target_x = dudraw.mouse_x()
        self.target_y = dudraw.mouse_y()
        pass

    def set_target(self,other):
        self.target_x = other.x_position
        self.target_y = other.y_postion


def main():
    key = ''
    dudraw.set_x_scale(0,1)
    dudraw.set_y_scale(0,1)

    dancer_list = []

    dudraw.set_canvas_size(400,400)
    d1 = Dancer(.5,.5)
    d2 = Dancer(.7,.5,)
    d3 = Dancer(.6,.7)
    dancer_list = [d1]
    dudraw.clear(dudraw.WHITE)
    while key != 'q':
        key = dudraw.next_key()
        dudraw.clear(dudraw.WHITE)
        for d in range(len(dancer_list)):
            dancer_list[d].move()
        for d in range(len(dancer_list)):
            if dancer_list[d] == dancer_list[0]:
                dancer_list[d].set_target_first()
            else:
                dancer_list[d].set_target(dancer_list[d-1])
        if key == 'n':
            dancer_list.append(Dancer())
        for d in range(len(dancer_list)):
            dancer_list[d].draw()

        dudraw.show(100)


while __name__ == '__main__':
    main()
