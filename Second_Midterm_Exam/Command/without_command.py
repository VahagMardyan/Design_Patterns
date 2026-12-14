class Editor:
    def __init__(self):
        self.text = ""

    def insert(self, t: str):
        self.text += t

    def delete(self, n: int):
        self.text = self.text[:-n]

    def __repr__(self):
        return self.text

editor = Editor()
editor.insert("Hello World")
print(editor) # Hello World
editor.delete(3) 
print(editor) # Hello Wo
