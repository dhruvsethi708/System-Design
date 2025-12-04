from abc import ABC, abstractmethod

class DocumentElement(ABC):
    @abstractmethod
    def render(self):
        pass

class TextElement(DocumentElement):
    def __init__(self, text):
        self.text = text

    def render(self):
        return self.text + "\n"
    
class ImageElement(DocumentElement):
    def __init__(self, image_path):
        self.image_path = image_path

    def render(self):
        return f"[Image: {self.image_path}]\n"

class NewLineElement(DocumentElement):
    def render(self):
        return "\n"
    
class TabSpaceElement(DocumentElement):
    def render(self):
        return "\t"
    
class Document:
    def __init__(self):
        self.elements = []

    def add_element(self, element: DocumentElement):
        self.elements.append(element)

    def render(self):
        return "".join(element.render() for element in self.elements)
    
class Persistence(ABC):
    @abstractmethod
    def save(self, data):
        pass

class FileStorage(Persistence):
    def __init__(self, filename="document.txt"):
        self.filename = filename

    def save(self, data):
        try:
            with open(self.filename, "w") as file:
                file.write(data)
            print(f"Document saved to {self.filename}")
        except IOError:
            print("Error: Unable to open file for writing.")

class DBStorage(Persistence):

    def save(self, data):
        # Simulate saving to a database
        print("Document saved to the database")

class DocumentEditor:
    def __init__(self, document: Document, storage: Persistence):
        self.document = document
        self.storage = storage
        self.rendered_document = ""

    def add_text(self, text):
        self.document.add_element(TextElement(text))

    def add_image(self, image_path):
        self.document.add_element(ImageElement(image_path))

    def add_new_line(self):
        self.document.add_element(NewLineElement())

    def add_tab_space(self):
        self.document.add_element(TabSpaceElement())

    def render_document(self):
        if not self.rendered_document:
            self.rendered_document = self.document.render()
        return self.rendered_document
    
    def save_document(self):
        self.storage.save(self.render_document())

    
if __name__ == "__main__":
    # Usage
    document = Document()
    storage = FileStorage()
    editor = DocumentEditor(document, storage)

    editor.add_text("Hello, world!")
    editor.add_new_line()
    editor.add_text("This is a real-world document editor example.")
    editor.add_new_line()
    editor.add_tab_space()
    editor.add_text("Indented text after a tab space.")
    editor.add_new_line()
    editor.add_image("picture.jpg")

    print(editor.render_document())
    editor.save_document()
            