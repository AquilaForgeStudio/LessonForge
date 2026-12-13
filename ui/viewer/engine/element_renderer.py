from ui.viewer.engine.element_factory import ElementFactory


class ElementRenderer:

    def __init__(self, canvas, base_path=None):
        self.canvas = canvas
        self.base_path = base_path
        self.elements = []

    def render(self, elements_data: list):
        self.clear()

        for data in elements_data:
            element = ElementFactory.create(
                data,
                parent=self.canvas,
                base_path=self.base_path
            )

            self.elements.append(element)

    def clear(self):
        for element in self.elements:
            element.deleteLater()

        self.elements.clear()