
from typing import ClassVar

from ui.viewer.engine.elements.audio_element import AudioElement
from ui.viewer.engine.elements.hyperlink_element import HyperlinkElement
from ui.viewer.engine.elements.image_element import ImageElement
from ui.viewer.engine.elements.input_element import InputElement
from ui.viewer.engine.elements.label_element import LabelElement
from ui.viewer.engine.elements.multiple_choice_element import MultipleChoiceElement
from ui.viewer.engine.elements.shape_element import ShapeElement
from ui.viewer.engine.elements.video_element import VideoElement


class ElementFactory:

    ELEMENT_TYPES: ClassVar[dict] = {
        "label": LabelElement,
        "image": ImageElement,
        "hyperlink": HyperlinkElement,
        "video" : VideoElement,
        "audio" : AudioElement,
        "shape" : ShapeElement,
        "input" : InputElement,
        "multiple" : MultipleChoiceElement,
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