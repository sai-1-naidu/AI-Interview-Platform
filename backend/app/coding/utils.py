import tempfile
import os


class FileUtils:

    @staticmethod
    def create_temp_file(
        code,
        extension
    ):

        file = tempfile.NamedTemporaryFile(
            suffix=extension,
            delete=False,
            mode="w"
        )

        file.write(code)

        file.close()

        return file.name


    @staticmethod
    def delete_file(path):

        if os.path.exists(path):
            os.remove(path)