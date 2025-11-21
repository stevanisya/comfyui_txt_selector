# text_choice_node.py

class TextSelector:
    """
    Text Selector

    - Always shows 10 text inputs (txt_1 ... txt_10)
    - User writes "3", "9", etc. in inputs_count_text
      => only first N text fields are used
    - User writes "1", "2", etc. in choice_index_text
      => selects which text becomes the output
    """

    RETURN_TYPES = ("STRING",)
    RETURN_NAMES = ("text",)
    FUNCTION = "pick_text"
    CATEGORY = "UnaCustom/Text"

    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                # User writes the number of text inputs they want (as TEXT)
                "inputs_count_text": (
                    "STRING",
                    {
                        "multiline": False,
                        "default": "3",
                    },
                ),

                # User writes which input to select (as TEXT)
                "choice_index_text": (
                    "STRING",
                    {
                        "multiline": False,
                        "default": "1",
                    },
                ),

                # 10 possible text inputs always shown
                "txt_1": ("STRING", {"multiline": True, "default": ""}),
                "txt_2": ("STRING", {"multiline": True, "default": ""}),
                "txt_3": ("STRING", {"multiline": True, "default": ""}),
                "txt_4": ("STRING", {"multiline": True, "default": ""}),
                "txt_5": ("STRING", {"multiline": True, "default": ""}),
                "txt_6": ("STRING", {"multiline": True, "default": ""}),
                "txt_7": ("STRING", {"multiline": True, "default": ""}),
                "txt_8": ("STRING", {"multiline": True, "default": ""}),
                "txt_9": ("STRING", {"multiline": True, "default": ""}),
                "txt_10": ("STRING", {"multiline": True, "default": ""}),
            }
        }

    def pick_text(
        self,
        inputs_count_text: str,
        choice_index_text: str,
        txt_1: str,
        txt_2: str,
        txt_3: str,
        txt_4: str,
        txt_5: str,
        txt_6: str,
        txt_7: str,
        txt_8: str,
        txt_9: str,
        txt_10: str,
    ):
        # Try to parse the inputs count
        try:
            inputs_count = int(inputs_count_text.strip())
        except:
            inputs_count = 1

        # Limit to [1, 10]
        inputs_count = max(1, min(inputs_count, 10))

        # Try to parse the selection index
        try:
            choice_index = int(choice_index_text.strip())
        except:
            choice_index = 1

        # Clamp to [1, inputs_count]
        choice_index = max(1, min(choice_index, inputs_count))

        # Build list of all 10 text inputs
        texts = [
            txt_1, txt_2, txt_3, txt_4, txt_5,
            txt_6, txt_7, txt_8, txt_9, txt_10
        ]

        # Use only the first N inputs
        active = texts[:inputs_count]

        # Select the chosen one (1-based index)
        return (active[choice_index - 1],)


NODE_CLASS_MAPPINGS = {
    "TextSelector": TextSelector,
}

NODE_DISPLAY_NAME_MAPPINGS = {
    "TextSelector": "Text Selector",
}