from abc import ABC, abstractmethod

class Editor:
    def __init__(self):
        self.text = ""

class Command(ABC):
    @abstractmethod
    def execute(self):
        pass

    @abstractmethod
    def undo(self):
        pass

class InsertCommand(Command):
    def __init__(self, editor: Editor, text: str):
        self.editor = editor
        self.text = text

    def execute(self):
        self.editor.text += self.text

    def undo(self):
        self.editor.text = self.editor.text[:-len(self.text)]

class DeleteCommand(Command):
    def __init__(self, editor: Editor, n: int):
        self.editor = editor
        self.n = n
        self.deleted = ""

    def execute(self):
        self.deleted = self.editor.text[-self.n:]
        self.editor.text = self.editor.text[:-self.n]

    def undo(self):
        self.editor.text += self.deleted

class CommandManager:
    def __init__(self):
        self.history: list[Command] = []

    def run(self, cmd: Command):
        cmd.execute()
        self.history.append(cmd)

    def undo(self):
        if self.history:
            self.history.pop().undo()

editor = Editor()
manager = CommandManager()
manager.run(InsertCommand(editor, "Hello World"))
print(editor.text) # Hello World
manager.run(DeleteCommand(editor, 6))
print(editor.text) # Hello
manager.undo()
print(editor.text) # Hello World
