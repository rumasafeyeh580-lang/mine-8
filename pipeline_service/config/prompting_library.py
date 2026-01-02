import json
from os import PathLike
from pathlib import Path
from typing import Dict

import yaml
from pydantic import RootModel

from modules.image_edit.prompting import TextPrompting


class PromptingLibrary(RootModel):
    root: Dict[str, TextPrompting]

    @property
    def promptings(self):
        return self.root

    @classmethod
    def from_file(cls, path: PathLike):
        """
        Load the promptings from the specified path.
        This method handles both .json and .yaml files.
        """
        path_obj = Path(path)
        with open(path_obj, "r", encoding="utf-8") as f:
            if path_obj.suffix == ".json":
                data = json.load(f)
            else:
                data = yaml.safe_load(f)
        return cls.model_validate(data)