'''
File name: zylla_project6_particles
Author: Jason Zylla
'''

import math
import dudraw
from dudraw import Color
import random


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


class Time:
    frame = 0

    def tick():
        Time.frame += 1

    def time():
        return Time.frame


class Particle:
    def __init__(self, position: Vector, velocity: Vector, size: float,lifetime):
        self.postion = position
        self.velocity = velocity
        self.size = size
        self.color =  Color(int(random.randint(0,255)), int(random.randint(0,255)), int(random.randint(0,255)))
        self.lifetime = lifetime

    def has_expired(self):
        if self.lifetime <= 0:
            return True
        else:
            return False

    def move(self):
        if self.has_expired() == False:
            self.postion.x = self.postion.x + self.velocity.x
            self.postion.y = self.postion.y + self.velocity.y
            self.lifetime -= 1


class AcceleratingParticle(Particle):
    def __init__(self, position, velocity, size, acc : Vector, lifetime):
        super().__init__(position, velocity, size, lifetime)
        self.acceleration = acc

    def move(self):
        super().move()
        self.velocity.x = self.velocity.x + self.acceleration.x
        self.velocity.y = self.velocity.y + self.acceleration.y


class FireworkParticle(AcceleratingParticle):
    def __init__(self, position, velocity, size, acc, lifetime):
        super().__init__(position, velocity, size, acc, lifetime)

    def draw(self):
        dudraw.set_pen_color(self.color)
        dudraw.filled_square(self.postion.x,self.postion.y,self.size)


class MarbleParticle(AcceleratingParticle):
    def __init__(self, position, velocity, size, acc, lifetime):
        super().__init__(position, velocity, size, acc, lifetime)
        self.color = dudraw.GRAY

    def draw(self):
        dudraw.set_pen_color(self.color)
        dudraw.filled_circle(self.postion.x,self.postion.y,self.size)


class SparkParticle(Particle):
    def __init__(self, position, velocity, size, lifetime):
        super().__init__(position, velocity, size, lifetime)
        self.color = dudraw.RED

    def draw(self):
        dudraw.set_pen_color(self.color)
        dudraw.line(self.postion.x,self.postion.y,-self.velocity.x+self.postion.x,-self.velocity.y+self.postion.y)


class FireParticle(Particle):
    def __init__(self, position, velocity, size, lifetime):
        super().__init__(position, velocity, size, lifetime)
        self.color_g = 255
        self.red_amount = 0

    def draw(self):
        dudraw.set_pen_color_rgb(255,self.color_g-self.red_amount,0)
        dudraw.filled_circle(self.postion.x,self.postion.y, self.size)
        self.red_amount  = min(self.red_amount + 20, 255)

    def move(self):
        super().move()
        self.size -= self.size/2


class ParticleContainer:
    def __init__(self, position: Vector, particles: list):
        self.position = position
        self.particles = particles

    def animate(self):
        for i in range(len(self.particles) - 1, -1, -1):
            particle = self.particles[i]
            particle.move()
            particle.draw()
            if particle.has_expired():
                del self.particles[i]


class Firework(ParticleContainer):
    def __init__(self, position, particles):
        super().__init__(position, particles)
        fire_list = [FireworkParticle(Vector(self.position.x,self.position.y),Vector(random.uniform(-.04,.04),random.uniform(-.04,.04)),.004,Vector(0,random.uniform(-.008,-.012)),50) for i in range(50)]
        self.particles.extend(fire_list)


class Marble(ParticleContainer):
    def __init__(self, position, particles):
        super().__init__(position, particles)
        marble_list = [MarbleParticle(Vector(random.uniform(0.05,1-.05), random.uniform(0.05,1-.05)),Vector(random.uniform(-.04,.04),random.uniform(-0.04,.04)),.005,Vector(0,random.uniform(-.001,.001)),1000) for i in range(10)]
        self.particles.extend(marble_list)

    def animate(self):
        super().animate()
        for marble in self.particles:
            if marble.postion.x <= 0 or marble.postion.x >= 1:
                marble.velocity.x *= -1
            if marble.postion.y <=0 or marble.postion.y >=1:
                marble.velocity.y *= -1

            for other_marbles in self.particles:
                distance = math.sqrt((other_marbles.postion.x - marble.postion.x)**2)
                if distance <= marble.size + other_marbles.size:
                    marble.velocity,other_marbles.velocity = other_marbles.velocity, marble.velocity


class Emitter(ParticleContainer):
    def __init__(self, position, fire_rate):
        super().__init__(position,[])
        self.fire_rate = fire_rate


class Fire(Emitter):
    def animate(self):
        fire_list = [FireParticle(Vector(self.position.x,self.position.y),Vector(random.uniform(-.002,.002),random.uniform(-.002,.005)),random.uniform(.01,.03),50) for i in range(self.fire_rate)]
        self.particles.extend(fire_list)
        super().animate()


class Sparkler(Emitter):
    def animate(self):
        sparkler_list =[SparkParticle(Vector(self.position.x,self.position.y),Vector(random.uniform(-.007,.007),random.uniform(-.007,.007)),.004,5) for i in range(self.fire_rate)]
        self.particles.extend(sparkler_list)
        super().animate()


def main():
    dudraw.set_canvas_size(400,400)
    sparks = Sparkler(Vector(.5,.5),5)
    fires = Fire(Vector(.1,.1),7)
    mar = Marble(Vector(.5,.5),[])
    work = Firework(Vector(.5,.8),[])
    animate_list = [sparks,fires,mar,work]

    while True:
        Time.tick()
        dudraw.clear()
        for types in animate_list:
            types.animate()
        dudraw.show(100)


if __name__ == '__main__':
    main()
