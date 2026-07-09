import argparse
import os
import subprocess
import sys
import venv
import zipfile


REQUIRED_IMPORTS = (
    "ebooklib",
    "bs4",
    "xhtml2pdf",
    "markdown",
    "pypdf",
    "markdownify",
)


def skill_dir():
    return os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))


def venv_python(venv_dir):
    if os.name == "nt":
        return os.path.join(venv_dir, "Scripts", "python.exe")
    return os.path.join(venv_dir, "bin", "python")


def imports_ok(python_path):
    code = "; ".join(f"import {name}" for name in REQUIRED_IMPORTS)
    result = subprocess.run(
        [python_path, "-c", code],
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )
    return result.returncode == 0


def ensure_venv(venv_dir):
    python_path = venv_python(venv_dir)
    if not os.path.exists(python_path):
        print(f"Creating virtual environment: {venv_dir}")
        venv.create(venv_dir, with_pip=True)

    if imports_ok(python_path):
        return python_path

    req_path = os.path.join(os.path.dirname(__file__), "requirements.txt")
    print("Installing EPUB converter dependencies...")
    subprocess.check_call([python_path, "-m", "pip", "install", "-r", req_path])
    return python_path


def safe_output_name(path):
    name = os.path.basename(os.path.normpath(path))
    if not name:
        name = "book.epub"
    return name + ".repacked.epub"


def repackage_directory_epub(input_dir, output_dir):
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.abspath(os.path.join(output_dir, safe_output_name(input_dir)))
    mimetype_path = os.path.join(input_dir, "mimetype")

    with zipfile.ZipFile(output_path, "w") as zf:
        if os.path.exists(mimetype_path):
            zf.write(mimetype_path, "mimetype", compress_type=zipfile.ZIP_STORED)

        for root, dirs, files in os.walk(input_dir):
            dirs.sort()
            files.sort()
            for filename in files:
                full_path = os.path.join(root, filename)
                rel_path = os.path.relpath(full_path, input_dir)
                if rel_path == "mimetype":
                    continue
                zf.write(full_path, rel_path, compress_type=zipfile.ZIP_DEFLATED)

    print(f"Repacked directory EPUB: {output_path}")
    return output_path


def prepare_input(path, output_dir):
    input_path = os.path.abspath(path)
    if not os.path.exists(input_path):
        raise FileNotFoundError(input_path)

    if os.path.isdir(input_path):
        return repackage_directory_epub(input_path, output_dir)

    return input_path


def main():
    parser = argparse.ArgumentParser(
        description="Bootstrap dependencies, normalize EPUB input, and run convert.py."
    )
    parser.add_argument("input", help="Path to a .epub file or an unpacked .epub directory")
    parser.add_argument(
        "--venv",
        default=os.path.join(os.getcwd(), "work", "epub-pro-converter-venv"),
        help="Virtualenv path. Defaults to ./work/epub-pro-converter-venv",
    )
    parser.add_argument(
        "--output-dir",
        default=os.path.join(os.getcwd(), "work"),
        help="Directory for repacked EPUBs when input is a directory. Defaults to ./work",
    )
    args = parser.parse_args()

    python_path = ensure_venv(os.path.abspath(args.venv))
    epub_path = prepare_input(args.input, os.path.abspath(args.output_dir))
    convert_path = os.path.join(os.path.dirname(__file__), "convert.py")
    subprocess.check_call([python_path, convert_path, epub_path])


if __name__ == "__main__":
    main()
