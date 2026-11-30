class Chef:
    def cook(self):
        print("Chef is cooking")
class Restaurant:
    def __init__(self):
        self.c = Chef()
    def serve_object(self):
        self.c.cook()
        print("Food is ready")
r = Restaurant()
r.serve_object()