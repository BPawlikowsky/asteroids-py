def boundsCheck(self):
    if self.position.x > self.screen_width + self.radius:
        self.position.x = 0
    elif self.position.x < -self.radius:
        self.position.x = self.screen_width
    elif self.position.y > self.screen_height + self.radius:
        self.position.y = 0
    elif self.position.y < -self.radius:
        self.position.y = self.screen_height
