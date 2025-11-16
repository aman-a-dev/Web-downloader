import os
import subprocess
import shutil
from urllib.parse import urlparse

def print_header():
    print("\033[1;32m\n--- Static Website Downloader ---\n")

def validate_url(url):
    parsed = urlparse(url)
    return bool(parsed.scheme and parsed.netloc)

def is_installed(program):
    return shutil.which(program) is not None

def install_wget(package_manager):
    try:
        cmd = f"sudo {package_manager} install wget -y"
        print(f"Installing wget using: {cmd}")
        subprocess.run(cmd, shell=True, check=True)
    except subprocess.CalledProcessError:
        print("Failed to install wget. Install it manually.")

def clone_website(web_url):
    parsed_url = urlparse(web_url)
    domain = parsed_url.netloc
    output_folder = domain.replace(".", "_")

    cmd = (
        f"wget -P {output_folder} "
        f"--mirror --recursive --no-clobber --page-requisites "
        f"--convert-links --adjust-extension --no-parent {web_url}"
    )

    print(f"\nDownloading website into: {output_folder}")
    print(f"Running: {cmd}\n")

    try:
        subprocess.run(cmd, shell=True, check=True)
        print("\nDownload completed successfully! 🎉")
        print(f"Website saved to folder: {output_folder}")
    except subprocess.CalledProcessError:
        print("Error while downloading website.")

def init():
    print_header()

    web_url = input("Enter website URL: ").strip()

    if not validate_url(web_url):
        print("❌ Invalid URL format!")
        return

    if not is_installed("wget"):
        print("🚨 wget is not installed!")
        package_manager = input("Enter your Linux package manager (apt/yum/pacman): ").strip()
        install_wget(package_manager)

    clone_website(web_url)

if __name__ == "__main__":
    init()