# AT THE END OF LESSON, COPY YOUR CODE FROM MINECRAFT HERE.
# THIS IS SO THAT YOU HAVE A RECORD OF YOUR CODE FROM MINECRAFT CODE BUILDER
# Function to teloport agent to me
def Teleport():
    agent.teleport_to_player()

player.on_chat("tp", Teleport)

def forward(steps):
    agent.move(FORWARD, steps)

player.on_chat("fw", forward)

def backwards(steps):
    agent.move(BACK, steps)

player.on_chat("bk", backwards)

def left(steps):
    agent.move(LEFT, steps)

player.on_chat("left", left)

def right(steps):
    agent.move(RIGHT, steps)

player.on_chat("right", right)

def upwords(steps):
    agent.move(UP, steps)

player.on_chat("up", upwords)

def downwards(steps):
    agent.move(DOWN, steps)

player.on_chat("down", downwards)

def TurnLeft():
    agent.turn(TurnDirection.LEFT)

player.on_chat("turn left", TurnLeft)

def TurnRight():
    agent.turn(TurnDirection.RIGHT)

player.on_chat("turn left", TurnRight)

def Obstaclecourse():
    agent.move(FORWARD, 4)
    agent.move(LEFT,4)
    agent.move(FORWARD, 3)
    agent.move(UP, 1)
    agent.move(FORWARD, 1)
    agent.move(UP, 1)
    agent.move(FORWARD, 1)
    agent.move(UP, 1)
    agent.move(FORWARD, 3)
    agent.move(DOWN, 1)
    agent.move(FORWARD, 1)
    agent.move(DOWN, 1)
    agent.move(FORWARD, 1)
    agent.move(DOWN, 1)
    
player.on_chat("ob", Obstaclecourse)



def chop(height):
    for i in range(height):
        agent.destroy(FORWARD)
        agent.collect_all()
        agent.destroy(BACK)
        agent.collect_all()
        agent.destroy(UP)
        agent.collect_all()
        agent.destroy(DOWN)
        agent.collect_all()
        agent.destroy(LEFT)
        agent.collect_all()
        agent.destroy(RIGHT)
        agent.collect_all()
        agent.move(UP, 1)
        


player.on_chat("r", chop)


def mine(height):
    for i in range(height):
        agent.destroy(FORWARD)
        agent.collect_all()
        agent.destroy(BACK)
        agent.collect_all()
        agent.destroy(UP)
        agent.collect_all()
        agent.destroy(DOWN)
        agent.collect_all()
        agent.destroy(LEFT)
        agent.collect_all()
        agent.destroy(RIGHT)
        agent.collect_all()
        agent.move(DOWN, 1)
player.on_chat("t", mine)


def wall(length):
    for j in range(4):
        for i in range(length):
            if agent.get_item_count(1) == 0:
               agent.transfer(64, 2, 1)
            agent.place(FORWARD)
            agent.move(LEFT, 1)
        agent.move(RIGHT, length)
        agent.move(UP, 1)
    

player.on_chat("wall", wall)





def roof(length, width):
    for j in range(width):
        for i in range(length):
            if agent.get_item_count(1) == 0:
               agent.transfer(64, 2, 1)
            agent.place(DOWN)
            agent.move(LEFT, 1)
        agent.move(RIGHT, length)
        agent.move(FORWARD, 1)
    

player.on_chat("roof", roof)