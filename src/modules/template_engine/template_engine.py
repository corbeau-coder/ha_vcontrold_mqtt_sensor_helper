from jinja2 import Environment, FileSystemLoader
from src.modules.xml_parser.xml_parser import CommandElement
from pathlib import Path
from loguru import logger
from yaml import dump_all
from abc import ABC, abstractmethod


class FileStorer(ABC):
    @abstractmethod
    def store(self, path: str, elements: list): ...

class FileIOStorer(FileStorer):
    def store(self, path: str, elements: list):
        try:
            with (open(path, "a") as fs):
                dump_all(elements, fs)
        except IOError:
            raise
       

class YamlRenderer():
    def aggregate_yaml(self, list_tmpl_renderer: list[str]) -> str:
        #aggregate all template parts
        pass

    def generate_template_yaml(self, list_cmdelem: list[CommandElement], tmpl_path: str) -> str:
        logger.debug(f"entering function with list_cmdelem, tmpl_path {list_cmdelem, tmpl_path}")
        p = Path(tmpl_path)
        env = Environment(loader=FileSystemLoader(p.parent, encoding="utf-8"))
        output_template = env.get_template(p.name)
        logger.debug("read successfully template file, now returning the rendering")
        return output_template.render(sensor_list=list_cmdelem)
    
    def write_yaml_file(self, tmpl_elements: list, yaml_file: str="configuration.yaml", storer: FileStorer = FileIOStorer()):
        storer.store(yaml_file, tmpl_elements)
        