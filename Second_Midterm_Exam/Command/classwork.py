from abc import ABC, abstractmethod

class Editor:
    def __init__(self):
        self.text = ''
        self.selection = ''

    def delete_selection(self):
        self.text = self.text.replace(self.selection, '', 1)

    def insert(self, s):
        self.text += s

class Command(ABC):
    def __init__(self, app: "Application", editor: Editor):
        self.app = app
        self.editor = editor
        self.backup = ''

    def save_backup(self):
        self.backup = self.editor.text

    def undo(self):
        self.editor.text = self.backup

    @abstractmethod
    def execute(self) -> bool:
        """True --> changed the text, keep for undo"""
        pass

class CopyCommand(Command):
    def execute(self):
        self.app.clipboard = self.editor.selection
        return False # copy changes nothing, no undo needed

class CutCommand(Command):
    def execute(self):
        self.save_backup()
        self.app.clipboard = self.editor.selection
        self.editor.delete_selection()
        return True

class PasteCommand(Command):
    def execute(self):
        self.save_backup()
        self.editor.insert(self.app.clipboard)
        return True

class Application:
    def __init__(self):
        self.editor = Editor()
        self.clipboard = ''
        self.history = []
        self.shortcuts = {
            "Ctrl+C": lambda: self.execute(CopyCommand(self, self.editor)),
            "Ctrl+X": lambda: self.execute(CutCommand(self, self.editor)),
            "Ctrl+V": lambda: self.execute(PasteCommand(self, self.editor)),
            "Ctrl+Z": self.undo
        }

    def execute(self, cmd: Command):
        if cmd.execute():
            self.history.append(cmd)

    def undo(self):
        if self.history:
            self.history.pop().undo()

    def press(self, key):
        self.shortcuts[key]()

    def __repr__(self):
        return self.editor.text

app = Application()
app.editor.text = 'Hello world'
app.editor.selection = 'world'
print(app)

app.press("Ctrl+X"); print("after cut:  ", repr(str(app)))
app.press("Ctrl+V"); print("after paste:", repr(str(app)))
app.press("Ctrl+Z"); print("after undo: ", repr(str(app)))
app.press("Ctrl+Z"); print("after undo: ", repr(str(app)))

