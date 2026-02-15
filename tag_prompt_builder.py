"""
ComfyUI Node: Tag Prompt Builder
Build structured tag-based prompts using customizable dropdown categories.
Works with Danbooru-style models (Illustrious, Pony, etc.) and many others via JSON config.
Edit prompt_tags.json to add custom tags/categories.
"""

import os
import json

# Shared config loader
def load_config():
    """Load shared configuration for tag prompt builder nodes"""
    config_path = os.path.join(os.path.dirname(__file__), "prompt_tags.json")  # Changed filename
    
    if os.path.exists(config_path):
        try:
            with open(config_path, 'r', encoding='utf-8') as f:
                return json.load(f)
        except Exception as e:
            print(f"Config load failed: {e}. Falling back to defaults.")  # Updated message
    
    # Return default config if file doesn't exist or fails to load
    default_config = {
        "nsfw": [
            "none",
            "nsfw",
            "nsfw, suggestive",
            "nsfw, explicit"
        ],
        "quality": [
            "none",
            "masterpiece, best quality",
            "masterpiece, best quality, absurdres",
            "masterpiece, best quality, absurdres, highres",
            "best quality, high quality",
            "high quality",
            "normal quality"
        ],
        "style": [
              "none",
              "anime",
              "realistic",
              "semi-realistic",
              "chibi",
              "sketch",
              "lineart",
              "watercolor",
              "oil painting",
              "cel shaded",
              "flat colors"
        ],
        "character_count": [
            "none",
            "1girl, solo",
            "1boy, solo",
            "2girls",
            "2boys",
            "1girl, 1boy",
            "3girls",
            "3boys",
            "multiple girls",
            "multiple boys"
        ],
        "background": [
            "none",
            "simple background",
            "white background",
            "transparent background",
            "detailed background",
            "outdoors",
            "indoors",
            "outdoors, nature",
            "outdoors, city",
            "outdoors, street",
            "indoors, room",
            "classroom"
        ],
        "lighting": [
            "none",
            "natural lighting",
            "soft lighting",
            "dramatic lighting",
            "backlighting",
            "rim lighting",
            "volumetric lighting",
            "sunset lighting",
            "moonlight",
            "studio lighting",
            "cinematic lighting"
        ],
        "camera": [
          "none",
          "close-up",
          "portrait",
          "upper body",
          "cowboy shot",
          "full body",
          "from above",
          "from below",
          "from side",
          "from behind",
          "dutch angle"
        ],
        "pose": [
          "none",
          "standing",
          "sitting",
          "lying down",
          "kneeling",
          "walking",
          "running",
          "jumping",
          "reaching out",
          "arms crossed",
          "hand on hip",
          "peace sign",
          "waving"
        ],
        "time": [
          "none",
          "day",
          "night",
          "dawn",
          "dusk",
          "sunset",
          "sunrise",
          "golden hour",
          "blue hour"
        ],
        "expression": [
          "none",
          "smile",
          "grin",
          "smirk",
          "laughing",
          "blushing",
          "embarrassed",
          "angry",
          "sad",
          "crying",
          "surprised",
          "serious",
          "neutral expression"
        ],
        "negative_quality": [
            "none",
            "lowres, bad quality",
            "lowres, bad quality, worst quality"
        ],
        "negative_artifacts": [
            "none",
            "blurry, deformed, ugly"
        ],
        "negative_composition": [
            "none",
            "cropped, out of frame, bad composition"
        ],
        "negative_anatomy": [
            "none",
            "bad anatomy, bad hands",
            "bad anatomy, bad hands, missing fingers"
        ],
        "text_issues": [
            "none",
            "signature, watermark, text",
            "signature, watermark, text, username, artist name"
        ]
    }
    
    # Save default config
    try:
        with open(config_path, 'w', encoding='utf-8') as f:
            json.dump(default_config, f, indent=2, ensure_ascii=False)
    except Exception as save_e:
        print(f"Failed to save default config: {save_e}")  # Updated message
    
    return default_config


class UniversalTagPromptBuilder:
    @classmethod
    def INPUT_TYPES(cls):
        tags = load_config()
        
        return {
            "required": {
                "NSFW": (tags["nsfw"], {"default": "none"}),
                "Quality": (tags["quality"], {"default": "masterpiece, best quality, absurdres"}),
                "Style": (tags["style"], {"default": "none"}),
                "Character": (tags["character_count"], {"default": "1girl, solo"}),
                "Pose": (tags["pose"], {"default": "none"}),
                "Camera": (tags["camera"], {"default": "none"}),
                "Lighting": (tags["lighting"], {"default": "none"}),
                "Time": (tags["time"], {"default": "none"}),
                "Background": (tags["background"], {"default": "none"}),
                "Custom": ("STRING", {
                    "multiline": True,
                    "default": "long hair, blue eyes, smile, looking at viewer"
                }),
                "Expression": (tags["expression"], {"default": "none"}),
            },
            "optional": {
                "separator": ("STRING", {"default": ", "}),
                "newlines": ("BOOLEAN", {"default": False}),
            }
        }
    
    RETURN_TYPES = ("STRING",)
    RETURN_NAMES = ("Positive Prompt",)
    FUNCTION = "build_positive"
    CATEGORY = "utils/prompt"
    
    def build_positive(self, NSFW, Quality, Style, Character, Pose, Camera, Lighting, Time, Expression, Background, Custom, separator=", ", newlines=False):
        """Build the complete prompt from selected tags"""
        prompt_parts = []
        
        if NSFW != "none":
            prompt_parts.append(NSFW)
        
        if Quality != "none":
            prompt_parts.append(Quality)
        
        if Style != "none":
            prompt_parts.append(Style)
        
        if Character != "none":
            prompt_parts.append(Character)

        if Pose != "none":
            prompt_parts.append(Pose)

        if Camera != "none":
            prompt_parts.append(Camera)

        if Lighting != "none":
            prompt_parts.append(Lighting)

        if Time != "none":
            prompt_parts.append(Time)

        if Expression != "none":
            prompt_parts.append(Expression)
        
        if Custom.strip():
            prompt_parts.append(Custom.strip())
        
        if Background != "none":
            prompt_parts.append(Background)
        
        prompt_parts = [p.strip() for p in prompt_parts if p.strip()]

        if newlines:
            join_str = separator.rstrip() + "\n" 
            final_prompt = join_str.join(prompt_parts)
            final_prompt = final_prompt.rstrip(separator.strip() + " \n")
        else:
            final_prompt = separator.join(prompt_parts)
            final_prompt = final_prompt.rstrip(separator.strip() + " \n")
        
        return (final_prompt,)


class UniversalNegativeTagBuilder:
    @classmethod
    def INPUT_TYPES(cls):
        tags = load_config()
        
        return {
            "required": {
                "Quality": (tags.get("negative_quality", ["none", "lowres, bad quality"]), {"default": "none"}),
                "Anatomy": (tags.get("negative_anatomy", ["none", "bad anatomy, bad hands"]), {"default": "none"}),
                "Text": (tags.get("text_issues", ["none", "signature, watermark, text"]), {"default": "none"}),
                "Artifacts": (tags.get("negative_artifacts", ["none"]), {"default": "none"}),
                "Composition": (tags.get("negative_composition", ["none"]), {"default": "none"}),
                "Custom": ("STRING", {"multiline": True, "default": ""}),
            },
            "optional": {
                "separator": ("STRING", {"default": ", "}),
                "newlines": ("BOOLEAN", {"default": False}),
            }
        }
    
    RETURN_TYPES = ("STRING",)
    RETURN_NAMES = ("Negative Prompt",)
    FUNCTION = "build_negative"
    CATEGORY = "utils/prompt"
    
    def build_negative(self, Quality, Anatomy, Text, Artifacts, Composition, Custom, separator=", ", newlines=False):
        negative_parts = []
        
        if Quality != "none":
            negative_parts.append(Quality)
        
        if Anatomy != "none":
            negative_parts.append(Anatomy)

        if Text != "none":
            negative_parts.append(Text)
        
        if Artifacts != "none":
            negative_parts.append(Artifacts)

        if Composition != "none":
            negative_parts.append(Composition)

        if Custom.strip():
            negative_parts.append(Custom.strip())

        negative_parts = [p.strip() for p in negative_parts if p.strip()]

        if newlines:
            join_str = separator.rstrip() + "\n"
            final_neg = join_str.join(negative_parts)
            final_neg = final_neg.rstrip(separator.strip() + " \n")
        else:
            final_neg = separator.join(negative_parts)
            final_neg = final_neg.rstrip(separator.strip() + " \n")
    
        return (final_neg,)


# Node registration
NODE_CLASS_MAPPINGS = {
    "UniversalTagPromptBuilder": UniversalTagPromptBuilder,
    "UniversalNegativeTagBuilder": UniversalNegativeTagBuilder
}

NODE_DISPLAY_NAME_MAPPINGS = {
    "UniversalTagPromptBuilder": "Tag Prompt Builder",
    "UniversalNegativeTagBuilder": "Negative Tag Builder"
}