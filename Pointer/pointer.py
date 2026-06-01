class Display:
    def __init__(self, width=5, height=5, pointer_x=0, pointer_y=0):
        self.width = width
        self.height = height
        self.grid = [0] * (self.width * self.height)
        self.pointer_x = pointer_x
        self.pointer_y = pointer_y
        
    def move_mouse_to(self, x, y):
        self.pointer_x = x
        self.pointer_y = y
        index = x + (y * self.width)
        if 0 <= index < len(self.grid):
            self.grid[index] = 1
            
    def display(self):
        result = ""
        for y in range(self.height):
            for x in range(self.width):
                index = x + (y * self.width)
                
                if x == self.pointer_x and y == self.pointer_y:
                    symbol = "P"
                elif self.grid[index] == 1:
                    symbol = "+"
                else:
                    symbol = "$"
                    
                result += symbol + " "
            result += "\n"
        return result

if __name__ == "__main__":
    print("This is only module file :(")
else:
    print("Welcome to Pointer v1.0-beta\nSource code: https://github.com/Ty645yyg/My-Projects-In-Python/blob/main/pointer.py")
