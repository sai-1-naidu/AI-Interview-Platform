import subprocess
import time

from app.coding.utils import FileUtils


class CodeExecutor:

    @staticmethod
    def execute_python(code):

        filename = FileUtils.create_temp_file(
            code,
            ".py"
        )

        start = time.time()

        result = subprocess.run(
            ["python", filename],
            capture_output=True,
            text=True,
            timeout=5
        )

        runtime = round(
            time.time() - start,
            3
        )

        FileUtils.delete_file(filename)

        return {
            "stdout": result.stdout,
            "stderr": result.stderr,
            "runtime": runtime
        }