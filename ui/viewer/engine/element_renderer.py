
from ui.viewer.engine.element_factory import ElementFactory


class ElementRenderer:

    def __init__(self, canvas, base_path=None):
        self.canvas = canvas
        self.base_path = base_path
        self.elements = []

    def render(self, elements_data: list):
        self.clear()

        new_elements = []

        try:
            for data in elements_data:
                element = ElementFactory.create(
                    data,
                    parent=self.canvas,
                    base_path=self.base_path
                )

                new_elements.append(element)

        except Exception:
            for element in new_elements:
                element.deleteLater()

            raise

        self.elements = new_elements

    def clear(self):
        for element in self.elements:
            element.deleteLater()

        self.elements.clear()
