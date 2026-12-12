
from typing import ClassVar

from ui.viewer.engine.elements.label_element import LabelElement


class ElementFactory:

    ELEMENT_TYPES: ClassVar[dict] = {
        "label": LabelElement,
    }

    @classmethod
    def create(
        cls,
        data: dict,
        parent=None,
        **kwargs
    ):
        element_type = data.get("type")

        element_class = cls.ELEMENT_TYPES.get(element_type)

        if element_class is None:
            raise ValueError(
                f"Unsupported element type: {element_type}"
            )

        return element_class(
            data,
            parent,
            **kwargs
        )
