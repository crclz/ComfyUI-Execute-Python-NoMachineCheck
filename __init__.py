from .execute_python import ExecutePython

NODE_TYPE = "ExecutePythonNoMachineCheck"

NODE_CLASS_MAPPINGS = {NODE_TYPE: ExecutePython}
NODE_DISPLAY_NAME_MAPPINGS = {NODE_TYPE: "Execute Python"}
WEB_DIRECTORY = "./js"

__all__ = ["NODE_CLASS_MAPPINGS", "NODE_DISPLAY_NAME_MAPPINGS", "WEB_DIRECTORY"]
