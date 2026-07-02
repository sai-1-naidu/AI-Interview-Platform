import os
import subprocess


class Compiler:

    @staticmethod
    def compile_java(file_path):

        result = subprocess.run(
            ["javac", file_path],
            capture_output=True,
            text=True
        )

        return result


    @staticmethod
    def compile_cpp(file_path):

        exe = file_path.replace(".cpp", ".exe")

        result = subprocess.run(
            ["g++", file_path, "-o", exe],
            capture_output=True,
            text=True
        )

        return result


    @staticmethod
    def compile_c(file_path):

        exe = file_path.replace(".c", ".exe")

        result = subprocess.run(
            ["gcc", file_path, "-o", exe],
            capture_output=True,
            text=True
        )

        return result