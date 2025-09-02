
class DragnDrop:
    def __init__(self,driver):
        self.driver=driver
    drag_xpath="//div[@id='draggable']"
    drop_xpath="//div[@id='droppable']"